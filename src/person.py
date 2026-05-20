from dataclasses import dataclass, field
from typing import List


@dataclass
class Email:
    id: int
    name: str


@dataclass
class Person:
    id: int
    name: str
    age: int
    emails: List[Email] = field(default_factory=list)


class PersonDAO:
    def isValidToInclude(self, p: Person) -> List[str]:
        errors: List[str] = []

        name_parts = [part for part in p.name.split() if part]
        if len(name_parts) < 2:
            errors.append("name must have at least 2 parts")
        if any(not part.isalpha() for part in name_parts):
            errors.append("name must contain only letters")

        if p.age < 1 or p.age > 200:
            errors.append("age must be between 1 and 200")

        if not p.emails:
            errors.append("person must have at least one email")
        else:
            for email in p.emails:
                if not _is_valid_email(email.name):
                    errors.append("email must be in the format name@domain.tld")
                    break

        return errors


def _is_valid_email(value: str) -> bool:
    if value.count("@") != 1:
        return False
    local, domain = value.split("@")
    if not local:
        return False
    if domain.count(".") != 1:
        return False
    host, tld = domain.split(".")
    return bool(host) and bool(tld)
