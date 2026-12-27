import random
import string

def run_code():
    alpha_list = list(string.ascii_lowercase)
    select_mode = input("Want to Encode or Decode? ").lower()
    text_org = input(f"Enter the Text to be {select_mode}d ")
    shift_num = int(input(f"Enter the Amount by which {text_org} must be Shifted through: "))
    cipher_text = ""
    for loop in text_org:
        if loop not in alpha_list:
            cipher_text += loop
        else:
            if "encode" in select_mode:
                shifted_position = alpha_list.index(loop)+shift_num
                shifted_position %= len(alpha_list)
                cipher_text += alpha_list[shifted_position]
            elif "decode" in select_mode:
                shifted_position = alpha_list.index(loop)-shift_num
                shifted_position %= len(alpha_list)
                cipher_text += alpha_list[shifted_position]
            else :
                print("Invalid Input!")
    print(f"The {select_mode}d Text for {text_org} is: {cipher_text}")
    play_code = input("Do You Want to Encode/Decode Again? ").lower()
    if "yes" in play_code:
        run_code()
    elif "no" in play_code:
        print("As You Wish , the Program Ends!")
    else:
        print("Invalid Input!")
run_code()