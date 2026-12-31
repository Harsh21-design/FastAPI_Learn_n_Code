# Pydantic & FastAPI Learning Notes

## 1. Why Use Pydantic? (`01_pydantic_why.py`)
In standard Python, type hints (e.g., `name: str, age: int`) are only for developer readability and IDE support—Python does **not** enforce them at runtime. If someone passes `"twenty-three"` for `age`, the function will still run without raising an error.

Pydantic solves this using `BaseModel`, which provides:
- **Type Validation:** Automatically checks that incoming data matches the expected types and raises a `ValidationError` if it does not.
- **Type Coercion:** Automatically converts compatible types when safe (e.g., `"23"` -> `23` for an `int` field, or `"45.5"` -> `45.5` for a `float` field).
- **Data Validation:** Enforces business rules and constraints (e.g., `age > 0`, valid email format).

```python
from pydantic import BaseModel

class Patients(BaseModel):
    name: str
    age: int
```

---

## 2. Dictionary Unpacking (`*` and `**`) & FastAPI
In Python, unpacking extracts elements from collections and passes them as arguments to functions or classes:
- **`*` (Single Star):** Unpacks a `list` or `tuple` into **positional arguments**.
- **`**` (Double Star):** Unpacks a `dict` into **keyword arguments (`key=value`)**.

```python
patient1_info = {"name": "harsh", "age": 23}

# Using ** unpacking:
patient1 = Patients(**patient1_info)

# Python executes this as:
patient1 = Patients(name="harsh", age=23)
```

### Why Dictionaries? And How FastAPI Automates This
- Web APIs receive data in **JSON** format, which Python parses into a **`dict`**.
- In FastAPI, you don't need to write `**` manually. When you define a route like:
  ```python
  @app.post("/patients")
  def create_patient(patient: Patients):
      return patient
  ```
  FastAPI automatically reads the incoming JSON body, converts it into a `dict`, runs `Patients(**data)` to validate/coerce all fields, and hands you a ready-to-use `Patients` object (or returns a `422 Unprocessable Entity` error if validation fails).

---

## 3. `Field`, `Annotated`, and Built-in Types
- **`Field(...)`:** Adds validation constraints, defaults, and metadata to model fields:
  - Numeric/length constraints: `gt=0`, `lt=81`, `max_length=50`
  - `strict=True`: Disables type coercion for that field (e.g., `"45.5"` will be rejected instead of converted to `float`).
  - `default=None`: Sets a default value when the field is omitted.
- **`Annotated[type, Field(...)]`:** The modern Python/Pydantic way to attach `Field` rules and API documentation metadata (`title`, `description`, `examples`) directly to a type hint.
- **Specialized Pydantic Types:**
  - `EmailStr`: Validates email format.
  - `AnyUrl`: Validates URL format.
  - `Optional[List[str]]`: Allows either a list of strings or `None`.
  - `Dict[str, str]`: Validates both keys and values as strings (2-level validation).

---

## 4. `@field_validator` (`02_field_validator.py`)
Use `@field_validator('field_name')` when you need custom validation or data transformation on a **single field** that `Field(...)` cannot express (e.g., formatting a name, checking an email domain).

```python
from pydantic import field_validator

class Patients(BaseModel):
    name: str

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.capitalize()  # "harsh" -> "Harsh"
```

### Understanding `cls`, `value`, and `@classmethod`
- **Why `cls` instead of `self`?**
  When you call `Patients(**patient1_info)`, Pydantic runs validation **before** creating the `patient1` object (`self`). Since `self` does not exist yet during validation, Pydantic passes the class itself (`cls`, i.e., `Patients`) as the first argument.
- **What is `value`?**
  `value` is the raw/coerced input for that specific field. Whatever you `return` from the validator becomes the final stored value on the model.
- **Why `@classmethod`?**
  In Python, a `@classmethod` receives the class (`cls`) as its first argument instead of an instance (`self`). Even though the method is written inside `Patients`, Python always passes `cls` automatically—if you omit `cls` from the parameters, Python will pass `Patients` into `value` and raise a `TypeError`.

### Why Must `@field_validator` Be Above `@classmethod`? (Decorator Order)
In Python, decorators are syntactic sugar for wrapping functions **from bottom to top**:

```python
@field_validator('name')
@classmethod
def transform_name(cls, value):
    ...
```

Under the hood, Python executes this as:
```python
transform_name = field_validator('name')(classmethod(transform_name))
```

1. **First (innermost):** `@classmethod` wraps `transform_name` and turns it into a `classmethod` descriptor object.
2. **Second (outermost):** `@field_validator('name')` receives that `classmethod` object, inspects it, and registers it with Pydantic's validation schema.

**What happens if you swap them?**
If `@classmethod` is on top, `@field_validator` runs first on a plain function, and then `@classmethod` wraps the result—which breaks Pydantic v2's registration and raises a `PydanticUserError` / `TypeError`.

---

## 5. `@model_validator` (`mode='before'` vs `mode='after'`) (`03_model_validator.py`)
Use `@model_validator` when validation or transformation depends on **multiple fields together** (e.g., *if `age > 60`, then `contact_details` must include an `emergency_number`*).

- **`mode='before'` (Runs BEFORE field validation):**
  - Receives `cls` and the **raw input data** (usually a `dict`) *before* Pydantic validates or converts any individual fields.
  - Requires `@classmethod` (just like `@field_validator`), because the model instance (`self`) does not exist yet.
  - Useful for cleaning, normalizing, or restructuring raw input data before field-level type checking runs.
  ```python
  @model_validator(mode='before')
  @classmethod
  def check_raw_data(cls, data):
      # 'data' is the raw dict before field validation
      return data
  ```

- **`mode='after'` (Runs AFTER field validation):**
  - Runs *after* all individual fields have been validated and type-converted.
  - Receives `self` (the full validated model instance), so you can access fields directly with dot notation (`self.age`, `self.contact_details`) and `return self`.
  ```python
  @model_validator(mode='after')
  def validate_emergency_contact(self):
      if self.age > 60 and 'emergency_number' not in self.contact_details:
          raise ValueError('Patients over 60 must have an emergency_number')
      return self
  ```
