total = 0
total_credit = 0
for i in range(20):
  name, credit, grade = map(str, input().split())
  if grade == 'P':
    continue
  elif grade == 'A+':
    total = total + 4.5 * float(credit)
  elif grade == 'A0':
    total = total + 4 * float(credit)
  elif grade == 'B+':
    total = total + 3.5 * float(credit)
  elif grade == 'B0':
    total = total + 3 * float(credit)
  elif grade == 'C+':
    total = total + 2.5 * float(credit)
  elif grade == 'C0':
    total = total + 2 * float(credit)
  elif grade == 'D+':
    total = total + 1.5 * float(credit)
  elif grade == 'D0':
    total = total + 1 * float(credit)
  total_credit = total_credit + float(credit)

print(total/total_credit)