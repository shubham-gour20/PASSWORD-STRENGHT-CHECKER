import re
import getpass

def check_password_strenght(password):
    score = 0
    suggestions=[]
    
    # check password lenght
    if len(password)>=12:
        score += 2
    elif len(password)>=8:
        score += 1
    else:
        suggestions.append("use atleast 12 characters")
   
    #check upper case letter
    if re.search(r"[A-z]",password):
        score +=1    
    else:
        suggestions.append("Add an uppercase letter")
   
    #check lowercase letters
    if re.search(r"[a-z]",password):
        score +=1 
    else:
        suggestions.append(" Add lowercase letter")
   
    #check numbers
    if re.search(r"\d",password):
         score +=1 
    else: 
        suggestions.append(" Add a number")
   
    #check special characters
    if re.search(r"[a-z A-Z 0-9]",password):
        score +=1 
    else:
        suggestions.append(" Add Special character")
    
    #check common weak passwords
    common_passwords=["password","123456789","qwerty","admin","password123"]
    if password.lower() in common_passwords:
        return "Very Weak",["Avoid commonly used passwords"]
    
    #Determine strenght
    if score <= 2:
        strenght = "weak"
    elif score <=4:
        strenght = "Moderate"
    else:
        strenght = "strong"
    
    return strenght,suggestions


def main():
    print("="*40)
    print("  PASSWORD STRENGHT CHECKER")
    print("="*40)
    
    
    password = input(" Enter a test password ")
    strenght,suggestion = check_password_strenght(password)
    
    print("\nPassword strenght",strenght)
    
    if strenght == "weak" or strenght == "Very Weak":
        print("\n[ERROR] WEAK APSSWORD")
        print("Please improve your password")
        
        for suggestion in suggestion:
            print("-",suggestion)
    elif strenght == "Moderate":
        print("\n[WARNING] Password is MODERATE ")
        for suggestion in suggestion:
                print("-",suggestion)
                 
    else:
         print("GOOD! All basic checks passed")
         print("\nNote: This tool does not save your password")
if __name__=="__main__":
    main()