import random
import os

questions = [
    ("half life adli oyunu kim qurub", ["Rockstar", "Valve", "CryTek", "Croteam"], 1),
    ("Samsung telefonu kim terefinen qurub", ["Lee Byung-chul", "Steve Jobs", "Shenzhen Zhixin", "Linus Torvalds"], 0),
 ("steam programini kim yaradib", ["Mark zuckerberg","Bill Gates","Gaben Newell"], 2),
  ("gta 6nin ilk traileri neçenci ildə youtubda paylasilib", ["2020","2026","2021","2023"], 3),
   ("sence en yaxsi pc novu hansidi", ["macbook","windows","linux","samsung"], 1),
   ("xboxsun ilk oyunu", ["doom 3","mortal combat","cod 1","halo combat evolved"], 3),
    ("sence hansi programda biz website qururuq", ["visual code","visual studio","TempleOs","arduino"], 0),
    ("pclerde orta kvadrat olan olcu hansidi", ["1280x600","1024x768","800x600","640x480"], 2),
    ("cpu yukselse ne bas verer", ["pcinin fps daha yaxsilasacaq","hecne bas vermez","pciden tustu qoxusu geler","bilmirem eee..."], 2),
     ("windowsda screenshot etmek ucun hansu short cutlar istifade etmek lazimdir", ["Win+Shift+S","Win+Printscr","Ctrl+Shift+N","Win+Ctrl+F4"], 1),

]
def save_to_file(filename, content):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(content + "\n")
def show_leaderboard():
    print("\nleaderboard ")
    if os.path.exists("leaderboard.txt"):
        with open("leaderboard.txt", "r") as f:
            print(f.read())
    else:
        print("hələ heç kim oynamayıb.")
def show_history():
    print("\noyun tarixcesi ")
    if os.path.exists("history.txt"):
        with open("history.txt", "r") as f:
            print(f.read())
    else:
        print("tarixçə boşdur.")
def play_game():
    name = input("Adınızı daxil edin: ")
    score = 0
    game_questions = list(questions)
    random.shuffle(game_questions)
    for q_text, options, correct_idx in game_questions:
        correct_answer = options[correct_idx]
        random_options = list(options)
        random.shuffle(random_options)
        print(f"\nsual: {q_text}")
        for i, opt in enumerate(random_options):
            print(f"{i+1}) {opt}")
        try:
            choice = int(input("cavabınızı seçin (rəqəm): ")) - 1
            if random_options[choice] == correct_answer:
                print("düzdür!")
                score += 10
            else:
                print(f"səhvdir! düzgün cavab: {correct_answer}")
        except:
            print("xəta baş verdi, sual keçildi.")
    print(f"\noyun bitdi! sizin xalınız: {score}")
    print(f"\noyun bitdi! sizin xalınız: {score}")
    save_to_file("leaderboard.txt", f"{name}: {score} xal")
    save_to_file("history.txt", f"User: {name}, Skor: {score}")
def main_menu():
    while True:
        print("\nquiz menu ")
        print("1. new game")
        print("2. leaderboard")
        print("3. history")
        print("4. exit")
        choice = input("seçiminizi edin: ")
        if choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            show_history()
        elif choice == "4":
            print("sağ olun!")
            break
        else:
            print("yanlış seçim!")
if __name__ == "__main__":
    main_menu()
