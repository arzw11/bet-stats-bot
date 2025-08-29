from fluent_compiler.bundle import FluentBundle
from fluentogram import (
    FluentTranslator,
    TranslatorHub,
    TranslatorRunner,
)


def create_translator_hub() -> TranslatorHub:
    translator_hub = TranslatorHub(
        locales_map={
            "en": "en",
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
        ],
        root_locale="en",
    )

    return translator_hub


def get_i18n() -> TranslatorRunner:
    hub = create_translator_hub()
    return hub.get_translator_by_locale(locale="en")
