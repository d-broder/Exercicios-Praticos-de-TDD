from src.person import Email, Person, PersonDAO


def test_person_valid_returns_empty_error_list():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria Silva",
        age=30,
        emails=[Email(id=1, name="maria@empresa.com")],
    )

    assert dao.isValidToInclude(person) == []


def test_person_name_with_one_part_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria",
        age=30,
        emails=[Email(id=1, name="maria@empresa.com")],
    )

    errors = dao.isValidToInclude(person)
    assert "name must have at least 2 parts" in errors


def test_person_name_with_numbers_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria 2Silva",
        age=30,
        emails=[Email(id=1, name="maria@empresa.com")],
    )

    errors = dao.isValidToInclude(person)
    assert "name must contain only letters" in errors


def test_person_age_below_1_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria Silva",
        age=0,
        emails=[Email(id=1, name="maria@empresa.com")],
    )

    errors = dao.isValidToInclude(person)
    assert "age must be between 1 and 200" in errors


def test_person_age_above_200_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria Silva",
        age=201,
        emails=[Email(id=1, name="maria@empresa.com")],
    )

    errors = dao.isValidToInclude(person)
    assert "age must be between 1 and 200" in errors


def test_person_without_email_is_invalid():
    dao = PersonDAO()
    person = Person(id=1, name="Maria Silva", age=30, emails=[])

    errors = dao.isValidToInclude(person)
    assert "person must have at least one email" in errors


def test_person_with_invalid_email_format_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria Silva",
        age=30,
        emails=[Email(id=1, name="maria@empresa")],
    )

    errors = dao.isValidToInclude(person)
    assert "email must be in the format name@domain.tld" in errors

def test_person_email_without_at_symbol_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria Silva",
        age=30,
        emails=[Email(id=1, name="maria.empresa.com")]
    )
    errors = dao.isValidToInclude(person)
    assert "email must be in the format name@domain.tld" in errors


def test_person_email_without_local_part_is_invalid():
    dao = PersonDAO()
    person = Person(
        id=1,
        name="Maria Silva",
        age=30,
        emails=[Email(id=1, name="@empresa.com")]
    )
    errors = dao.isValidToInclude(person)
    assert "email must be in the format name@domain.tld" in errors