from Engine import Engine
from Fact import HypothesisFact, DiagnosisFact


class DiagnosisSystem:
    def __init__(self):
        self.engine=Engine()
        self.setup_rules()

    def setup_rules(self):
        @self.engine.rule(
            condition=['symptom_no_power','symptom_no_led'],
            name="R01",
            description="Компьютер не включается и нет индикации → проблемы с питанием"
        )
        def rule_no_power(facts):
            return HypothesisFact('power_supply', 'dead', 0.9)

        @self.engine.rule(
            condition=['symptom_shutdown_games', 'symptom_loud_fan'],
            name="R02",
            description="Выключается в играх и шумит кулер → перегрев процессора"
        )
        def rule_overheat(facts):
            return HypothesisFact('cpu', 'overheat', 0.85)

        @self.engine.rule(
            condition=['symptom_bsod', 'symptom_bsod_code'],
            name="R03",
            description="Синий экран → проблемы с памятью"
        )
        def rule_ram_issue(facts):
            bsod_code = facts.get('symptom_bsod_code')
            if bsod_code and bsod_code.value == 'MEMORY_MANAGEMENT':
                return HypothesisFact('ram', 'faulty', 0.9)
            elif bsod_code:
                return HypothesisFact('ram', 'faulty', 0.6)
            return HypothesisFact('ram', 'faulty', 0.5)

        @self.engine.rule(
            condition=['symptom_artifacts'],
            name="R04",
            description="Артефакты на экране → проблемы с видеокартой"
        )
        def rule_gpu_issue(facts):
            return HypothesisFact('gpu', 'faulty', 0.95)

        @self.engine.rule(
            condition=['symptom_click_sounds', 'symptom_slow_pc'],
            name="R05",
            description="Щелчки и медленная работа → проблемы с HDD"
        )
        def rule_hdd_issue(facts):
            return HypothesisFact('hdd', 'failing', 0.85)

        @self.engine.rule(
            condition=['symptom_popups', 'symptom_slow_pc'],
            name="R06",
            description="Реклама и тормоза → возможные вирусы"
        )
        def rule_virus_issue(facts):
            return HypothesisFact('system', 'infected', 0.75)

        @self.engine.rule(
            condition=['hyp_power_supply'],
            name="D01",
            description="Вынесение диагноза по блоку питания"
        )
        def diagnose_power(facts):
            power_hyp = facts.get('hyp_power_supply')
            if power_hyp and power_hyp.state=="dead":
                return DiagnosisFact(
                    'Неисправность блока питания',
                    '1. Проверьте кабель питания\n2. Проверьте кнопку включения\n3. Замените блок питания',
                    0.9
                )
            return None

        @self.engine.rule(
            condition=['hyp_cpu'],
            name="D02",
            description="Вынесение диагноза по перегреву"
        )
        def diagnose_overheat(facts):
            cpu_hyp = facts.get('hyp_cpu')
            if cpu_hyp and cpu_hyp.state == 'overheat':
                return DiagnosisFact(
                    'Перегрев процессора',
                    '1. Очистите компьютер от пыли\n2. Проверьте работу кулера\n3. Замените термопасту',
                    0.85
                )
            return None

        @self.engine.rule(
            condition=['hyp_gpu'],
            name="D03",
            description="Вынесение диагноза по видеокарте"
        )
        def diagnose_gpu(facts):
            gpu_hyp = facts.get('hyp_gpu')
            if gpu_hyp and gpu_hyp.state == 'faulty':
                return DiagnosisFact(
                    'Неисправность видеокарты',
                    '1. Переустановите драйверы\n2. Проверьте температуру GPU\n3. Проверьте видеокарту в другом ПК',
                    0.95
                )
            return None

        @self.engine.rule(
            condition=['hyp_ram'],
            name="D04",
            description="Вынесение диагноза по оперативной памяти"
        )
        def diagnose_ram(facts):
            ram_hyp = facts.get('hyp_ram')
            if ram_hyp and ram_hyp.state == 'faulty':
                return DiagnosisFact(
                    'Проблемы с оперативной памятью',
                    '1. Запустите MemTest86\n2. Почистите контакты ОЗУ\n3. Попробуйте по одной планке памяти',
                    0.9
                )
            return None

        @self.engine.rule(
            condition=['hyp_hdd'],
            name="D05",
            description="Вынесение диагноза по жесткому диску"
        )
        def diagnose_hdd(facts):
            hdd_hyp = facts.get('hyp_hdd')
            if hdd_hyp and hdd_hyp.state == 'failing':
                return DiagnosisFact(
                    'Проблемы с жестким диском',
                    'Сделайте бэкап данных.\n2. Проверьте диск через CrystalDiskInfo\n3. Замените диск',
                    0.85
                )
            return None

        @self.engine.rule(
            condition=['hyp_system'],
            name="D06",
            description="Вынесение диагноза по вирусам"
        )
        def diagnose_virus(facts):
            virus_hyp = facts.get('hyp_system')
            if virus_hyp and virus_hyp.state == 'infected':
                return DiagnosisFact(
                    'Возможное вирусное заражение',
                    '1. Запустите полную проверку антивирусом\n2. Проверьте автозагрузку\n3. Выполните чистую загрузку Windows',
                    0.75
                )
            return None