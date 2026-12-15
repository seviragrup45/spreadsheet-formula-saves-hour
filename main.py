import os

ENTRY = """Clean, dedupe & sort a messy name list (Excel 365 + Google Sheets)
Names in A2:A1001; paste in C2:
=LET(x,MAP(A2:A1001,LAMBDA(v,PROPER(TRIM(v)))),SORT(UNIQUE(FILTER(x,x<>""))))
Trims spaces, fixes caps, drops blanks, removes duplicates differing only in case/spacing, sorts A-Z, spills down — replacing Find & Replace, Remove Duplicates, blank-row deletion and sorting.

Example A2:A9 (rest blank):
"  jANE   DOE " | "JOHN SMITH" | "jane doe" | (blank)
" alice  brown" | "John  Smith" | "ALICE BROWN " | "mary lee"
Spills into C2:C5:
Alice Brown
Jane Doe
John Smith
Mary Lee

Use when: an imported sign-up/guest/CRM list is messy and you need one clean A-Z list.

Error checklist:
- Keep cells below C2 empty, else #SPILL! (Excel) / #REF! (Sheets).
- Not for emails/codes/acronyms: PROPER makes "PT ABC"->"Pt Abc", "McDonald"->"Mcdonald".
- Non-breaking spaces (CHAR 160) from web copy may survive TRIM; replace first.
- Rows below A1001 ignored; accents stay distinct (Jose ≠ José).
"""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        print(ENTRY)

if __name__ == "__main__":
    main()
