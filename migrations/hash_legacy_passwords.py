#!/usr/bin/env python3
"""One-time, idempotent migration of legacy plaintext account passwords."""

import argparse

from model.database import session
from model.entity import Admin, Customer
from model.tools.passwords import is_password_hash, hash_password


def migrate_passwords(model, dry_run: bool) -> int:
    changed = 0
    for account in session.query(model).all():
        current = account.password
        if current and not is_password_hash(current):
            if not dry_run:
                # Assign the mapped column directly to avoid re-running UI input validation.
                account._password = hash_password(current)
            changed += 1
    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Report how many legacy password values would be hashed without changing data.",
    )
    args = parser.parse_args()

    try:
        admin_count = migrate_passwords(Admin, args.dry_run)
        customer_count = migrate_passwords(Customer, args.dry_run)
        if not args.dry_run:
            session.commit()
        print(
            f"{'Would hash' if args.dry_run else 'Hashed'} "
            f"{admin_count} administrator and {customer_count} customer password(s)."
        )
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    main()
