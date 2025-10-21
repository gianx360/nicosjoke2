#!/usr/bin/env python3

def ask_question():
    while True:
        answer = input("What do you call a river that thinks it's a lake? ").strip().lower()
        if answer in ["the nile", "nile", "denial"]:
            success_art = r"""
                                     )
                            )      ((     (
                           (        ))     )
                    )       )      //     (
               _   (        __    (     ~->>
        ,-----' |__,_~~___<'__`)-~__--__-~->> <
        | //  : | -__   ~__ o)____)),__ - '> >-  >
        | //  : |- \_ \ -\_\ -\ \ \ ~\_  \ ->> - ,  >>
        | //  : |_~_\ -\__\ \~'\ \ \, \__ . -<-  >>
        `-----._| `  -__`-- - ~~ -- ` --~> >
         _/___\_    //)_`//  | ||]
   _____[_______]_[~~-_ (.L_/  ||
  [____________________]' `\_,/'/
    ||| /          |||  ,___,'./
    ||| \          |||,'______|
    ||| /          /|| I==||
    ||| \       __/_||  __||__
-----||-/------`-._/||-o--o---o---
  ~~~~~'
"""
            print(success_art)
            print(" That's right you smart, intelligent, funny, amazing, extremely sexy being.... well done!!!!")
            break
        else:
            print("No mother fucker, try again.\n")

def main():
    ask_question()
    again = input("\nDo you want another question? [y/n] ").strip().lower()
    if again == "y":
        print("Sorry, nothing here right now — come back another time.")
    else:
        print("Great, I had nothing for you anyway — bye!")

if __name__ == "__main__":
    main()
