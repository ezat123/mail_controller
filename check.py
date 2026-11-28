from mailroom import read_subscribers

text = read_subscribers()

if type(text) == str:
    print("PASS: the file is read as a string")
else:
    print("FAIL: expected a string, got", type(text))

email_count = text.count("@")
if email_count == 24:
    print("PASS: there are 24 emails")
else:
    print("FAIL: expected 24 emails, got", email_count)

daily_count = text.count(",daily-drinkers,")
if daily_count == 8:
    print("PASS: daily-drinkers has 8 rows")
else:
    print("FAIL: expected 8 daily-drinkers rows, got", daily_count)
