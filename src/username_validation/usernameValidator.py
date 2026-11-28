#Import regex package (we'll use this for whitelisting)
import re

#Define min/max variables
MIN_LENGTH = 5
MAX_LENGTH = 12
#Define whitelist regex pattern to allow only letters + numbers
ALLOWED_PATTERN = re.compile(r"[A-Za-z0-9]+")

def validate_username(username):
    errors = []

    # If username is not a string, return error
    if not isinstance(username, str):
        return ["Username must be text"]

    # Check if username is between max/min length, logs if not
    if len(username) < MIN_LENGTH:
        errors.append(
            f"Username is too short ({len(username)} characters). Minimum is {MIN_LENGTH}."
        )
    elif len(username) > MAX_LENGTH:
        errors.append(
            f"Usename is too long ({len(username)} characters). Maximum is {MAX_LENGTH}"
        )

    # Now we'll use re.fullmatch() to check that characters in username 
    # matches ALLOWED_PATTERN regex. If not, log the specific invalid characters and log error.
    if username and not ALLOWED_PATTERN.fullmatch(username):
        invalid = sorted({c for c in username if not re.fullmatch(r"[A-Za-z0-9]", c)})
        shown = ", ".join(repr(c) for c in invalid)
        errors.append(
            f"Username contains invalid characters: {shown}. Only letters and numbers are allowed."
        )

    return errors

def main():
    print("----- Student Portal Username Validator -----\n")
    print(f"Please enter a username between {MIN_LENGTH} - {MAX_LENGTH} characters long\n")
    print (f"If you want to exit the program, please type quit\n")

    # Wait for user input. Then, check using validate_username. 
    # Print any error messages that come up.
    while True:
        username = input("Enter a username: ")
        if username.strip().lower() == "quit":
            print("Goodbye.")
            break

        errors = validate_username(username)
        if errors:
            print("INVALID:")
            for message in errors:
                print(f"  - {message}")
        else:
            print(f"VALID: '{username}' is an acceptable username.")
        print()


if __name__ == "__main__":
    main()