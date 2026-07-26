import os
import sys
from pathlib import Path
import django
from django.core.management import call_command

# Подключаем настройки Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')  # Проверь имя папки с settings (config или Backend)
django.setup()

BASE_DIR = Path(__file__).resolve().parent
FIXTURES_DIR = BASE_DIR / "fixtures"
OUTPUT_FILE = FIXTURES_DIR / "fixtures_dump.json"


def dump_fixtures():
    FIXTURES_DIR.mkdir(exist_ok=True)
    print("📦 Выдёргиваем данные из базы данных в UTF-8...")

    try:
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            call_command(
                'dumpdata',
                indent=4,
                stdout=f
            )
        print(f"✅ Фикстура успешно сохранена в: {OUTPUT_FILE}")
    except Exception as e:
        print(f"❌ Ошибка при дампе данных: {e}")


if __name__ == "__main__":
    dump_fixtures()