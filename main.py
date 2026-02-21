from DiagnosisSystem import DiagnosisSystem
from InterFace import InterFace

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    system=DiagnosisSystem()
    ui = InterFace()

    print("ЭКСПЕРТНАЯ СИСТЕМА: ДИАГНОСТИКА ПК")
    print("=" * 50)
    ui.input(system.engine)
    system.engine.run()
    ui.output(system.engine)
