# Movie CSV import format

## File structure

The CSV header must contain these columns:

```csv
title,genre,release_date,actors,resume
```

## Columns

### 1. `title` (required)
- **Type:** string
- **Max length:** 500 characters
- **Example:** `"The Godfather"`

### 2. `genre` (required)
- **Type:** string (genre name)
- **Description:** the movie's genre. The genre **must already exist** in the database.
- **Example:** `"Drama"`, `"Action"`, `"Comedy"`, `"Crime"`, `"Science Fiction"`
- **Important:** genres are matched by exact name. If the genre does not exist, the movie is skipped.

### 3. `release_date` (optional)
- **Type:** date in `YYYY-MM-DD` format
- **Validation:** year must be >= 1900
- **Example:** `1972-03-24`
- **May be empty:** yes

### 4. `actors` (optional)
- **Type:** string (comma-separated names)
- **Format:** `"Name1, Name2, Name3"`
- **Important:** actors **must already exist** in the database. Unknown actors are ignored, but the movie is still created.
- **Example:** `"Marlon Brando, Al Pacino, James Caan"`
- **May be empty:** yes

### 5. `resume` (optional)
- **Type:** string (synopsis)
- **Max length:** 500 characters
- **May be empty:** yes

## Full example

```csv
title,genre,release_date,actors,resume
The Godfather,Crime,1972-03-24,"Marlon Brando, Al Pacino, James Caan","The story of the Corleone family, one of the most powerful organized crime families."
Pulp Fiction,Crime,1994-10-14,"John Travolta, Samuel L. Jackson, Uma Thurman","The lives of two hitmen, a boxer and others intertwine in Los Angeles."
The Matrix,Science Fiction,1999-03-31,"Keanu Reeves, Laurence Fishburne, Carrie-Anne Moss","A programmer discovers that reality is a simulation."
```

## Example with empty optional fields

```csv
title,genre,release_date,actors,resume
Movie Without Date,Drama,,,
Movie Without Actors,Action,2020-01-01,,
Complete Movie,Comedy,2015-06-15,"Will Smith, Martin Lawrence","Two cops go undercover at a school."
```

## Import command

```bash
# Locally
python manage.py import_movies file.csv

# With Docker
docker compose exec flix_web python manage.py import_movies file.csv
```

## Validation rules

1. **Title:** required, cannot be empty
2. **Genre:** required and must exist (exact name match)
3. **Release date:** `YYYY-MM-DD`, minimum year 1900
4. **Resume:** at most 500 characters
5. **Actors:** must exist (exact names). Unknown actors are ignored, but the movie is created.

## Recommended import order

1. Genres
2. Actors
3. Movies

## Notes

- The file must be **UTF-8** encoded.
- Wrap fields that contain commas (actor lists, synopses) in double quotes (`"`).
- At the end, the command prints a summary with the number of movies created and skipped, plus any errors.
