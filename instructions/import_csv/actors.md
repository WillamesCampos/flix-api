# Actor CSV import format

## File structure

The CSV header must contain these columns:

```csv
name,birthday,nationality
```

## Columns

### 1. `name` (required)
- **Type:** string
- **Description:** the actor's full name
- **Max length:** 200 characters
- **Example:** `"Leonardo DiCaprio"`

### 2. `birthday` (required)
- **Type:** date in `YYYY-MM-DD` format
- **Description:** the actor's date of birth
- **Example:** `1974-11-11`, `1929-10-16`

### 3. `nationality` (required)
- **Type:** string (nationality code)
- **Accepted values:**
  - `USA`: United States of America
  - `BRA`: Brazil
- **Important:** the value must match one of the options exactly (uppercase)

## Full example

```csv
name,birthday,nationality
Leonardo DiCaprio,1974-11-11,USA
Fernanda Montenegro,1929-10-16,BRA
Tom Hanks,1956-07-09,USA
Wagner Moura,1976-06-27,BRA
Meryl Streep,1949-06-22,USA
Robert De Niro,1943-08-17,USA
Al Pacino,1940-04-25,USA
Denzel Washington,1954-12-28,USA
Morgan Freeman,1937-06-01,USA
Samuel L. Jackson,1948-12-21,USA
```

## Import command

```bash
# Locally
python manage.py import_actors file.csv

# With Docker
docker compose exec flix_web python manage.py import_actors file.csv
```

## Validation rules

1. **Name:** required, cannot be empty
2. **Birthday:** required `YYYY-MM-DD` format and a valid date
3. **Nationality:** required, exactly `USA` or `BRA` (uppercase)

## Notes

- The file must be **UTF-8** encoded.
- The first line must be the header: `name,birthday,nationality`.
- Wrap names that contain commas in double quotes (`"`).
