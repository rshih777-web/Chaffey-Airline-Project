def print_seats(seats):
  print("\nSeat Availability:")
  for row in seats:
      for seat in row:
          if seat is None:
              print("[Available]", end=" ")
          else:
              print(f"[{seat[:12]}]", end=" ")  # Only first 12 characters of name
      print()

def calculate_price_and_discount(seat_type, age):
  if seat_type == "first":
      price = 500
  else:  # "coach"
      price = 199

  # Apply discount
  if age < 7 or age >= 65:
      discount = 0.20
      price *= (1 - discount)

  return price

def get_change(payment, price):
  change = payment - price
  denominations = {
      100: 0,
      20: 0,
      5: 0,
      1: 0,
      0.25: 0,
      0.10: 0,
      0.05: 0,
      0.01: 0
  }

  for denom in denominations:
      if change >= denom:
          denominations[denom] = int(change // denom)
          change -= denominations[denom] * denom

  return denominations, round(change, 2)

def make_reservation(seats, seat_type, price, row, seat_num, name):
  if seats[row][seat_num] is not None:
      print("Seat is already taken.")
      return False
  seats[row][seat_num] = name
  print(f"Reservation for {name} confirmed in {seat_type} class.")
  return True

def change_reservation(seats):
  seat_type = input("Enter seat type to change (first/coach): ").lower()
  row = int(input("Enter row number: "))
  seat_num = int(input("Enter seat number: "))

  if seats[row][seat_num] is None:
      print("The seat is not reserved yet.")
      return

  print(f"Current reservation: {seats[row][seat_num]}")
  new_name = input("Enter new passenger's name: ")
  seats[row][seat_num] = new_name
  print(f"Reservation changed to {new_name}.")

def main():
  # 8 first class seats, 40 coach seats
  first_class_seats = [[None] * 4 for _ in range(2)]  # 2 rows, 4 seats each
  coach_seats = [[None] * 8 for _ in range(5)]        # 5 rows, 8 seats each

  while True:
      print("\n1) Make a new first class reservation")
      print("2) Make a new coach class reservation")
      print("3) Change an existing reservation")
      print("4) Print the listing of seats")
      print("5) Quit")
      choice = input("Enter your choice (1-5): ")

      if choice == '1':  # Make first class reservation
          print_seats(first_class_seats)
          row = int(input("Enter row number (0-1): "))
          seat_num = int(input("Enter seat number (0-3): "))
          name = input("Enter passenger's name: ")
          age = int(input("Enter passenger's age: "))
          price = calculate_price_and_discount("first", age)
          print(f"Total cost: ${price:.2f}")
          payment = float(input("Enter payment amount: "))

          if payment >= price:
              make_reservation(first_class_seats, "first", price, row, seat_num, name)
              change = payment - price
              if change > 0:
                  denominations, remaining_change = get_change(payment, price)
                  print("Change to return:")
                  for denom, count in denominations.items():
                      if count > 0:
                          print(f"${denom} bills: {count}")
                  if remaining_change > 0:
                      print(f"Remaining change in coins: ${remaining_change:.2f}")
          else:
              print("Insufficient payment. Reservation not made.")

      elif choice == '2':  # Make coach class reservation
          print_seats(coach_seats)
          row = int(input("Enter row number (0-4): "))
          seat_num = int(input("Enter seat number (0-7): "))
          name = input("Enter passenger's name: ")
          age = int(input("Enter passenger's age: "))
          price = calculate_price_and_discount("coach", age)
          print(f"Total cost: ${price:.2f}")
          payment = float(input("Enter payment amount: "))

          if payment >= price:
              make_reservation(coach_seats, "coach", price, row, seat_num, name)
              change = payment - price
              if change > 0:
                  denominations, remaining_change = get_change(payment, price)
                  print("Change to return:")
                  for denom, count in denominations.items():
                      if count > 0:
                          print(f"${denom} bills: {count}")
                  if remaining_change > 0:
                      print(f"Remaining change in coins: ${remaining_change:.2f}")
          else:
              print("Insufficient payment. Reservation not made.")

      elif choice == '3':  # Change reservation
          change_reservation(first_class_seats)
          change_reservation(coach_seats)

      elif choice == '4':  # Print seats
          print_seats(first_class_seats)
          print_seats(coach_seats)

      elif choice == '5':  # Quit
          print("Thank you for using Chaffey Airlines reservation system!")
          break
      else:
          print("Invalid choice. Please try again.")

if __name__ == "__main__":
  main()