#be a member
#bill value > 5000
#not using coupons
#only vegetables

is_member = input("is a member ?") == "yes"

bill_value = float(input("your bill value ="))

is_coupons_applied = input("are coupons applied yes/no = " ) == "yes"

are_vegetables_only = input("Buy only vegetable yes/no ?") == "yes"

is_eligible = (is_member and bill_value > 5000 and not is_coupons_applied and are_vegetables_only )

if is_eligible:
    print(f"your bill discount is {bill_value * 0.2}")

else:
    print("you are not eligible for discounts")