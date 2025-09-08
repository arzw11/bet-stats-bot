from fluent_compiler.bundle import FluentBundle
from fluentogram import (
    FluentTranslator,
    TranslatorHub,
    TranslatorRunner,
)


def create_translator_hub() -> TranslatorHub:
    translator_hub = TranslatorHub(
        locales_map={
            "ru": ("ru", "en"),
            "en": ("en", "ru"),
        },
        translators=[
            FluentTranslator(
                locale="en",
                translator=FluentBundle.from_files(
                    locale="en-US",
                    filenames=[
                        "src/app/bot/locales/en/LC_MESSAGES/txt.ftl",
                    ],
                ),
            ),
            FluentTranslator(
                locale="ru",
                translator=FluentBundle.from_files(
                    locale="ru-RU",
                    filenames=[
                        "src/app/bot/locales/ru/LC_MESSAGES/txt.ftl",
                    ],
                ),
            ),
        ],
    )

    return translator_hub


def get_i18n(locale: str) -> TranslatorRunner:
    hub = create_translator_hub()
    return hub.get_translator_by_locale(locale=str)
