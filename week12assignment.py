def process_fitness_data(filename):
    activity_totals = {}
    iron_athletes = []
    with open("workout_log.txt", "r") as file:
        for line in file:
            line = line.strip()
            name, activity, cardio_min, strength_min = line.split(',')
            valid = True
            try:
                cardio = int(cardio_min)
                strength = int(strength_min)
            except ValueError:
                valid = False
            if valid:
               total_minutes = cardio + strength
               if activity in activity_totals:
                current_total = activity_totals[activity]
                new_total = current_total + total_minutes
                activity_totals[activity] = new_total
               else:
                activity_totals[activity] = total_minutes
               if total_minutes > 90:
                iron_athletes.append((name, total_minutes))
    return activity_totals, iron_athletes
        
def save_fitness_report(activity_totals, iron_athletes):
    with open("fitness_report.txt", "w") as file:
        print("ACTIVITY TYPE TOTALS (Minutes)")
        print("------------------------------")
        for activity, total in activity_totals.items():
            print(f"{activity}: {total} minutes")
        print("IRON ATHLETES (> 90 mins)")
        print("-------------------------")
        for athlete in iron_athletes:
            print(f"{athlete[0]} ({athlete[1]} mins)")

activity_totals, iron_athletes = process_fitness_data("workout_log.txt")
save_fitness_report(activity_totals, iron_athletes)

