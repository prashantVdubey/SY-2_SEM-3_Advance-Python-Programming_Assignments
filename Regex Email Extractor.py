import re


def extract_emails(text):
    # Pattern: username + @ + domain + . + top-level domain (at least 2 letters)
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(email_pattern, text)


if __name__ == "__main__":
    sample_text = """
    Hello team, please send your lab reports to prashant.dubey@mituniversity.edu.in
    or submit a backup copy to faculty_support2026@gmail.com.
    Invalid entries like user@.com or admin@site should be ignored.
    """

    found_emails = extract_emails(sample_text)
    print("Extracted Email Addresses:")
    for email in found_emails:
        print(f" - {email}")
