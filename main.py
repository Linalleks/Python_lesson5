import file_operations
import os.path
import random
from faker import Faker


RUNIC_ALPHABET = {
    'а': 'а͠',
    'б': 'б̋',
    'в': 'в͒͠',
    'г': 'г͒͠',
    'д': 'д̋',
    'е': 'е͠',
    'ё': 'ё͒͠',
    'ж': 'ж͒',
    'з': 'з̋̋͠',
    'и': 'и',
    'й': 'й͒͠',
    'к': 'к̋̋',
    'л': 'л̋͠',
    'м': 'м͒͠',
    'н': 'н͒',
    'о': 'о̋',
    'п': 'п̋͠',
    'р': 'р̋͠',
    'с': 'с͒',
    'т': 'т͒',
    'у': 'у͒͠',
    'ф': 'ф̋̋͠',
    'х': 'х͒͠',
    'ц': 'ц̋',
    'ч': 'ч̋͠',
    'ш': 'ш͒͠',
    'щ': 'щ̋',
    'ъ': 'ъ̋͠',
    'ы': 'ы̋͠',
    'ь': 'ь̋',
    'э': 'э͒͠͠',
    'ю': 'ю̋͠',
    'я': 'я̋',
    'А': 'А͠',
    'Б': 'Б̋',
    'В': 'В͒͠',
    'Г': 'Г͒͠',
    'Д': 'Д̋',
    'Е': 'Е',
    'Ё': 'Ё͒͠',
    'Ж': 'Ж͒',
    'З': 'З̋̋͠',
    'И': 'И',
    'Й': 'Й͒͠',
    'К': 'К̋̋',
    'Л': 'Л̋͠',
    'М': 'М͒͠',
    'Н': 'Н͒',
    'О': 'О̋',
    'П': 'П̋͠',
    'Р': 'Р̋͠',
    'С': 'С͒',
    'Т': 'Т͒',
    'У': 'У͒͠',
    'Ф': 'Ф̋̋͠',
    'Х': 'Х͒͠',
    'Ц': 'Ц̋',
    'Ч': 'Ч̋͠',
    'Ш': 'Ш͒͠',
    'Щ': 'Щ̋',
    'Ъ': 'Ъ̋͠',
    'Ы': 'Ы̋͠',
    'Ь': 'Ь̋',
    'Э': 'Э͒͠͠',
    'Ю': 'Ю̋͠',
    'Я': 'Я̋',
    ' ': ' '
}
SKILLS = [
    'Стремительный прыжок',
    'Электрический выстрел',
    'Ледяной удар',
    'Стремительный удар',
    'Кислотный взгляд',
    'Тайный побег',
    'Ледяной выстрел',
    'Огненный заряд',
]
LOWER_LEVEL = 3
UPPER_LEVEL = 18


def generate_character():
    runic_skills = []
    gender = random.choice([True, False])
    fake = Faker('ru_RU')

    for skill in random.sample(SKILLS, 3):
        runic_skill = ''
        for letter in skill:
            runic_skill = runic_skill + RUNIC_ALPHABET[letter]
        runic_skills.append(runic_skill)

    character_card = {
        'first_name':
            fake.first_name_male() if gender else fake.first_name_female(),
        'last_name':
            fake.last_name_male() if gender else fake.last_name_female(),
        'job': fake.job(),
        'town': fake.city(),
        'strength': random.randint(LOWER_LEVEL, UPPER_LEVEL),
        'agility': random.randint(LOWER_LEVEL, UPPER_LEVEL),
        'endurance': random.randint(LOWER_LEVEL, UPPER_LEVEL),
        'intelligence': random.randint(LOWER_LEVEL, UPPER_LEVEL),
        'luck': random.randint(LOWER_LEVEL, UPPER_LEVEL),
        'skill_1': runic_skills[0],
        'skill_2': runic_skills[1],
        'skill_3': runic_skills[2]
    }
    return character_card


def main():
    filename = 'cards/character'
    extension = '.svg'
    new_filename = filename + extension
    filename_counter = 1

    os.makedirs('cards', exist_ok=True)

    for number in range(10):
        while os.path.exists(new_filename):
            new_filename = filename + '_' + str(filename_counter) + extension
            filename_counter += 1
        file_operations.render_template(
            'src/charsheet.svg', new_filename, generate_character()
        )


if __name__ == '__main__':
    main()
