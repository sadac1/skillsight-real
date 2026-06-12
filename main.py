import json

def main() :
    user_input = input("What skills do you have? ")
    clean_user_input = fix_messy_skills(user_input)
    user_skills = normalize_skills(clean_user_input)

    user_ideal_job = input("What is your ideal job? ")
    required_skills = find_job_skills(user_ideal_job.lower())
    if required_skills == None :
        print("Job doesn't exist in our database.")
    else :
        missing = find_skill_gaps(user_skills, required_skills)
        rate = match_rate(missing, required_skills)
        print(f"You have {rate}% of required skills.")
        if rate != 100 :
            print("Your skill gaps:", missing)
        else:
            print("No skill gap detected. Congrats!")

def fix_messy_skills(user_input) :
    fixed_skills1 = user_input.split(",")
    fixed_skills2 = [skill.strip().lower() for skill in fixed_skills1]
    return fixed_skills2

def normalize_skills(fixed_skills) :
    fixed_skills1 = [aliases[skill] if skill in aliases else skill for skill in fixed_skills]
    return fixed_skills1

def find_job_skills(user_ideal_job) :
    if user_ideal_job in job_roles:
        return job_roles[user_ideal_job]
    else:
        return None

def find_skill_gaps(user_skills, required_skills) :
    
    missing = []

    for skill in required_skills:
        if skill.lower() not in user_skills:
            missing.append(skill)
    return missing

def match_rate(missing_skills, required_skills) :
    return ((len(required_skills)-len(missing_skills)) / len(required_skills)) * 100

with open("aliases.json","r") as f:
    aliases = json.load(f)

with open("job_roles.json","r") as f:
    job_roles = json.load(f)

if __name__ == "__main__" :
    main()