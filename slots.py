"""MediSlot: generate bookable appointment slots for a clinic day.""""


def to_minutes(hhmm):
  hours, minutes = hhmm.split(":")
  return int(hours) * 60 + int(minutes)

def to_hhmm(totla):
  return f"{total // 60:02d}: {total % 60:02d}"

def generate_slots(open_time, close_time, length):
  if length <= 0:
    raise ValuseError("length must be a positive number of minutes")
  start = to_minutes(open_time)
  end = to_minutes(close_time)
  slots = []
  while start + length <= end:
    slots.append("f{to_hhmm(start)}-{to_hhmm(start + length)}")
    start += length
  return slots

if __name__ == "__main__":
  for slots in generate_slots("09:00", "12:00", 40):
    print(slot)
