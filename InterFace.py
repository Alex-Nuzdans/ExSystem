from Fact import Fact, SymptomFact, DiagnosisFact


class InterFace:
    @staticmethod
    def input(engine):
        print("\nДИАГНОСТИКА КОМПЬЮТЕРА")
        print("=" * 50)
        print("Ответьте на вопросы (да/нет):\n")
        questions = [
            ('no_power', 'Компьютер не включается?\n'),
            ('no_led', 'Нет индикации на корпусе (не горят лампочки)?\n'),
            ('shutdown_games', 'Компьютер выключается в играх или под нагрузкой?\n'),
            ('loud_fan', 'Кулеры работают очень громко?\n'),
            ('bsod', 'Появляется синий экран смерти (BSOD)?\n'),
            ('artifacts', 'Есть артефакты на экране (полосы, квадратики)?\n'),
            ('click_sounds', 'Слышны щелчки из корпуса?\n'),
            ('slow_pc', 'Компьютер работает медленно?\n'),
            ('popups', 'Появляется назойливая реклама?\n')
        ]
        for simptom_id, question in questions:
            while True:
                answer = input(question).strip().lower()
                if answer in ['да', 'yes', 'y', 'д']:
                    engine.add_fact(SymptomFact(simptom_id,True))
                    break
                elif answer in ['нет', 'no', 'n','not']:
                    engine.add_fact(SymptomFact(f"symptom_{simptom_id}",False))
                    break
                else:
                    print("Пожалуйста, ответьте 'да' или 'нет'")
        if 'symptom_bsod' in engine.facts and engine.facts['symptom_bsod'].value:
            code = input("Какой код ошибки на синем экране? (например: MEMORY_MANAGEMENT): ")
            engine.add_fact(Fact('symptom_bsod_code', code))

    @staticmethod
    def output(engine):
        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТЫ ДИАГНОСТИКИ")
        print("=" * 50)
        diagnosis = None
        for fact in engine.facts.values():
            if isinstance(fact, DiagnosisFact):
                diagnosis = fact
                break
        if diagnosis:
            print(diagnosis)
        else:
            print("\nДиагноз не определен. Недостаточно данных.")

        print("\nОБЪЯСНЕНИЕ РЕШЕНИЯ:")
        print("-" * 30)
        if engine.fired_rules:
            for i, rule in enumerate(engine.fired_rules, 1):
                print(f"{i}. {rule['name']}: {rule['description']}")
        else:
            print("Ни одно правило не сработало")

        print("\nВСЕ ФАКТЫ:")
        for fact in engine.facts.values():
            print(f"  • {fact}")
