import re
import csv
from collections import Counter

# ---------------------------------
# EXTRACT EMAILS
# ---------------------------------

def extract_emails(text):

    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    emails = re.findall(pattern, text)

    return emails

# ---------------------------------
# SAVE TXT
# ---------------------------------

def save_txt(emails):

    with open(
        "extracted_emails.txt",
        "w",
        encoding="utf-8"
    ) as file:

        for email in emails:

            file.write(email + "\n")

# ---------------------------------
# SAVE CSV
# ---------------------------------

def save_csv(emails):

    with open(
        "email_report.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Email",
            "Domain"
        ])

        for email in emails:

            domain = email.split("@")[1]

            writer.writerow([
                email,
                domain
            ])

# ---------------------------------
# DOMAIN ANALYSIS
# ---------------------------------

def analyze_domains(emails):

    domains = []

    for email in emails:

        domain = email.split("@")[1]

        domains.append(domain)

    return Counter(domains)

# ---------------------------------
# MAIN PROGRAM
# ---------------------------------

def main():

    print("=" * 50)
    print("EMAIL EXTRACTOR AUTOMATION")
    print("=" * 50)

    filename = input(
        "\nEnter Input File Name: "
    )

    try:

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            content = file.read()

        all_emails = extract_emails(content)

        unique_emails = sorted(
            list(set(all_emails))
        )

        save_txt(unique_emails)

        save_csv(unique_emails)

        domain_stats = analyze_domains(
            unique_emails
        )

        print("\nEMAILS FOUND")

        for email in unique_emails:

            print(email)

        print("\nSTATISTICS")
        print("-" * 30)

        print(
            "Total Emails Found:",
            len(all_emails)
        )

        print(
            "Unique Emails:",
            len(unique_emails)
        )

        print(
            "Domains Found:",
            len(domain_stats)
        )

        print("\nDOMAIN ANALYSIS")

        for domain, count in domain_stats.items():

            print(
                f"{domain} : {count}"
            )

        print(
            "\nResults saved to:"
        )

        print(
            "1. extracted_emails.txt"
        )

        print(
            "2. email_report.csv"
        )

    except FileNotFoundError:

        print(
            "\nFile Not Found!"
        )

    except Exception as e:

        print(
            "\nError:",
            e
        )

# ---------------------------------
# START
# ---------------------------------

if __name__ == "__main__":
    main()
