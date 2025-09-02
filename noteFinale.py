name = input("Nom de l'étudiant: ")
noteTP1 = float(input("Note TP 1 /10: ")) / 10
noteTP2 = float(input("Note TP 2 /10: ")) / 10
exam1 = float(input("Note Exam 1 /100: ")) / 100
exam2 = float(input("Note Exam 2 /100:  ")) / 100

pondérationNoteTP1 = 0.2
pondérationNoteTP2 = 0.3
pondérationNoteExam1 = 0.2
pondérationNoteExam2 = 0.3

noteFinale = (noteTP1 * pondérationNoteTP1 + noteTP2 * pondérationNoteTP2 + exam1 * pondérationNoteExam1 + exam2 * pondérationNoteExam2) * 100

print(f"La note finale de {name} est: {noteFinale:.2f}/100")