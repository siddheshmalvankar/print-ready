from __future__ import annotations

from typing import Any


LANGUAGES = {
    "en": {"id": "en", "code": "en", "name": "English", "fontFamilies": ["Inter"]},
    "mr": {"id": "mr", "code": "mr", "name": "मराठी", "fontFamilies": ["Noto Sans Devanagari"]},
    "hi": {"id": "hi", "code": "hi", "name": "हिन्दी", "fontFamilies": ["Noto Sans Devanagari"]},
    "ta": {"id": "ta", "code": "ta", "name": "தமிழ்", "fontFamilies": ["Noto Sans Tamil"]},
    "te": {"id": "te", "code": "te", "name": "తెలుగు", "fontFamilies": ["Noto Sans Telugu"]},
    "kn": {"id": "kn", "code": "kn", "name": "ಕನ್ನಡ", "fontFamilies": ["Noto Sans Kannada"]},
}

LANGUAGE_FONTS = {
    "en": "Inter",
    "mr": "Noto Sans Devanagari",
    "hi": "Noto Sans Devanagari",
    "ta": "Noto Sans Tamil",
    "te": "Noto Sans Telugu",
    "kn": "Noto Sans Kannada",
}

INVITATION_CATEGORIES = [
    {
        "id": "invitations-house-warming",
        "slug": "house-warming-invitation",
        "name": {"en": "House Warming", "mr": "गृहप्रवेश", "hi": "गृह प्रवेश"},
        "keywords": ["house warming", "gruhapravesh", "griha pravesh", "invitation"],
        "primary_languages": ["mr", "hi", "en"],
    },
    {
        "id": "invitations-birthday",
        "slug": "birthday-invitation",
        "name": {"en": "Birthday", "mr": "वाढदिवस", "hi": "जन्मदिन"},
        "keywords": ["birthday", "party", "invitation", "kids"],
        "primary_languages": ["en", "hi", "mr", "ta", "te", "kn"],
    },
    {
        "id": "invitations-baby-shower",
        "slug": "baby-shower-invitation",
        "name": {"en": "Baby Shower", "mr": "डोहाळे जेवण", "hi": "गोद भराई"},
        "keywords": ["baby shower", "godh bharai", "dohale jevan", "invitation"],
        "primary_languages": ["mr", "hi", "en"],
    },
    {
        "id": "invitations-naming-ceremony",
        "slug": "naming-ceremony-invitation",
        "name": {"en": "Naming Ceremony", "mr": "नामकरण", "hi": "नामकरण"},
        "keywords": ["naming ceremony", "namkaran", "baby name", "invitation"],
        "primary_languages": ["mr", "hi", "en", "ta", "te", "kn"],
    },
    {
        "id": "invitations-satyanarayan-pooja",
        "slug": "satyanarayan-pooja-invitation",
        "name": {"en": "Satyanarayan Pooja", "mr": "सत्यनारायण पूजा", "hi": "सत्यनारायण पूजा"},
        "keywords": ["satyanarayan", "pooja", "puja", "invitation"],
        "primary_languages": ["mr", "hi", "en"],
    },
    {
        "id": "invitations-engagement",
        "slug": "engagement-invitation",
        "name": {"en": "Engagement", "mr": "साखरपुडा", "hi": "सगाई"},
        "keywords": ["engagement", "sagai", "sakharpuda", "invitation"],
        "primary_languages": ["en", "hi", "mr", "ta", "te", "kn"],
    },
    {
        "id": "invitations-wedding-save-the-date",
        "slug": "wedding-save-the-date",
        "name": {"en": "Wedding Save The Date", "mr": "लग्नाची तारीख", "hi": "शादी सेव द डेट"},
        "keywords": ["wedding", "save the date", "marriage", "invitation"],
        "primary_languages": ["en", "hi", "mr", "ta", "te", "kn"],
    },
    {
        "id": "invitations-festival",
        "slug": "festival-invitation",
        "name": {"en": "Festival Invitations", "mr": "सण निमंत्रण", "hi": "त्योहार निमंत्रण"},
        "keywords": ["festival", "diwali", "ganpati", "haldi kumkum", "invitation"],
        "primary_languages": ["mr", "hi", "en", "ta", "te", "kn"],
    },
]

EDUCATION_CATEGORIES = [
    {
        "id": "education-alphabet-tracing",
        "slug": "alphabet-tracing-worksheet",
        "name": {"en": "Alphabet Tracing", "mr": "इंग्रजी अक्षर सराव", "hi": "अंग्रेजी अक्षर अभ्यास"},
        "keywords": ["alphabet", "tracing", "worksheet", "kids"],
        "primary_languages": ["en"],
    },
    {
        "id": "education-number-tracing",
        "slug": "number-tracing-worksheet",
        "name": {"en": "Number Tracing", "mr": "अंक सराव", "hi": "संख्या अभ्यास"},
        "keywords": ["number", "tracing", "worksheet", "math"],
        "primary_languages": ["en", "hi", "mr"],
    },
    {
        "id": "education-barakhadi",
        "slug": "barakhadi-worksheet",
        "name": {"en": "Barakhadi Worksheets", "mr": "बाराखडी वर्कशीट", "hi": "बारहखड़ी वर्कशीट"},
        "keywords": ["barakhadi", "marathi", "worksheet", "बाराखडी"],
        "primary_languages": ["mr"],
    },
    {
        "id": "education-hindi-swar",
        "slug": "hindi-swar-worksheet",
        "name": {"en": "Hindi Swar Worksheets", "hi": "हिन्दी स्वर वर्कशीट"},
        "keywords": ["hindi", "swar", "vowels", "worksheet", "स्वर"],
        "primary_languages": ["hi"],
    },
    {
        "id": "education-hindi-vyanjan",
        "slug": "hindi-vyanjan-worksheet",
        "name": {"en": "Hindi Vyanjan Worksheets", "hi": "हिन्दी व्यंजन वर्कशीट"},
        "keywords": ["hindi", "vyanjan", "consonants", "worksheet", "व्यंजन"],
        "primary_languages": ["hi"],
    },
    {
        "id": "education-essay-writing",
        "slug": "essay-writing-sheet",
        "name": {"en": "Essay Writing Sheets", "mr": "निबंध लेखन पत्रक", "hi": "निबंध लेखन शीट"},
        "keywords": ["essay", "writing", "school", "worksheet"],
        "primary_languages": ["en", "hi", "mr"],
    },
    {
        "id": "education-multiplication-charts",
        "slug": "multiplication-chart",
        "name": {"en": "Multiplication Charts", "mr": "पाढे तक्ता", "hi": "पहाड़ा चार्ट"},
        "keywords": ["multiplication", "tables", "math", "chart"],
        "primary_languages": ["en", "hi", "mr", "ta", "te", "kn"],
    },
    {
        "id": "education-flash-cards",
        "slug": "flash-cards",
        "name": {"en": "Flash Cards", "mr": "फ्लॅश कार्ड्स", "hi": "फ्लैश कार्ड्स"},
        "keywords": ["flash cards", "learning", "kids", "printable"],
        "primary_languages": ["en", "hi", "mr", "ta", "te", "kn"],
    },
    {
        "id": "education-coloring-sheets",
        "slug": "coloring-sheet",
        "name": {"en": "Coloring Sheets", "mr": "रंगभरण पत्रक", "hi": "रंग भरो शीट"},
        "keywords": ["coloring", "activity", "kids", "printable"],
        "primary_languages": ["en", "hi", "mr"],
    },
    {
        "id": "education-school-activity",
        "slug": "school-activity-sheet",
        "name": {"en": "School Activity Sheets", "mr": "शाळा उपक्रम पत्रक", "hi": "स्कूल एक्टिविटी शीट"},
        "keywords": ["school", "activity", "worksheet", "printable"],
        "primary_languages": ["en", "hi", "mr"],
    },
]

INVITATION_VARIANTS = [
    ("classic", "Classic", "#7A271A", "#FDF7ED"),
    ("modern", "Modern", "#0F8B62", "#EEF9F4"),
    ("premium", "Premium", "#8B1E3F", "#FFF1F5"),
]

EDUCATION_VARIANTS = [
    ("practice", "Practice", "#2563EB", "#EFF6FF"),
    ("classroom", "Classroom", "#0F8B62", "#F0FDF4"),
    ("bold", "Bold", "#B45309", "#FFF7ED"),
]

IMAGE_POOL = [
    "https://images.unsplash.com/photo-1604014238170-4def1e4e6fcf?auto=format&fit=crop&w=1200&q=80",
    "https://images.unsplash.com/photo-1519741497674-611481863552?auto=format&fit=crop&w=1200&q=80",
    "https://images.unsplash.com/photo-1530103862676-de8c9debad1d?auto=format&fit=crop&w=1200&q=80",
    "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?auto=format&fit=crop&w=1200&q=80",
    "https://images.unsplash.com/photo-1456735190827-d1262f71b8a3?auto=format&fit=crop&w=1200&q=80",
    "https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=1200&q=80",
]


def _localized_title(base: dict[str, str], variant_name: str, language: str) -> dict[str, str]:
    english = f"{base['en']} {variant_name}"
    title = {"en": english}
    if language != "en":
        title[language] = f"{base.get(language, base['en'])} {variant_name}"
    for code in ("mr", "hi"):
        if code in base:
            title.setdefault(code, f"{base[code]} {variant_name}")
    return title


def _description(name: str, category_name: dict[str, str], language: str, is_invitation: bool) -> dict[str, str]:
    product_type = "invitation" if is_invitation else "educational printable"
    localized = category_name.get(language, category_name["en"])
    return {
        "en": f"A manually curated {product_type} template for {category_name['en']}. Personalize text and export deterministic print-ready files.",
        language: f"{localized} साठी तयार केलेले क्यूरेटेड प्रिंटेबल टेम्पलेट." if language in {"mr", "hi"} else f"Curated printable template for {localized}.",
    }


def _fields(is_invitation: bool) -> list[dict[str, Any]]:
    if is_invitation:
        return [
            {"id": "name", "label_key": "form.name", "kind": "text", "required": True, "max_length": 80},
            {"id": "eventDate", "label_key": "form.date", "kind": "text", "required": True, "max_length": 40},
            {"id": "venue", "label_key": "form.venue", "kind": "text", "required": True, "max_length": 160},
            {"id": "message", "label_key": "form.message", "kind": "text", "required": False, "max_length": 180},
        ]
    return [
        {"id": "studentName", "label_key": "form.studentName", "kind": "text", "required": False, "max_length": 80},
        {"id": "className", "label_key": "form.className", "kind": "text", "required": False, "max_length": 40},
        {"id": "practiceText", "label_key": "form.practiceText", "kind": "text", "required": False, "max_length": 240},
    ]


def _text_elements(language: str, accent: str, is_invitation: bool) -> list[dict[str, Any]]:
    font = LANGUAGE_FONTS[language]
    if is_invitation:
        return [
            {
                "field_id": "name",
                "box": {"x": 130, "y": 520, "width": 980, "height": 110},
                "font_family": font,
                "font_size": 56,
                "min_font_size": 28,
                "color": accent,
                "align": "center",
                "line_height": 1.15,
            },
            {
                "field_id": "eventDate",
                "box": {"x": 180, "y": 720, "width": 880, "height": 80},
                "font_family": font,
                "font_size": 40,
                "min_font_size": 24,
                "color": "#202124",
                "align": "center",
                "line_height": 1.15,
            },
            {
                "field_id": "venue",
                "box": {"x": 180, "y": 850, "width": 880, "height": 150},
                "font_family": font,
                "font_size": 32,
                "min_font_size": 20,
                "color": "#202124",
                "align": "center",
                "line_height": 1.2,
            },
            {
                "field_id": "message",
                "box": {"x": 180, "y": 1050, "width": 880, "height": 180},
                "font_family": font,
                "font_size": 28,
                "min_font_size": 18,
                "color": "#3F3F46",
                "align": "center",
                "line_height": 1.2,
            },
        ]
    return [
        {
            "field_id": "studentName",
            "box": {"x": 90, "y": 90, "width": 560, "height": 64},
            "font_family": font,
            "font_size": 28,
            "min_font_size": 18,
            "color": "#202124",
            "align": "left",
            "line_height": 1.15,
        },
        {
            "field_id": "className",
            "box": {"x": 700, "y": 90, "width": 420, "height": 64},
            "font_family": font,
            "font_size": 28,
            "min_font_size": 18,
            "color": "#202124",
            "align": "right",
            "line_height": 1.15,
        },
        {
            "field_id": "practiceText",
            "box": {"x": 110, "y": 260, "width": 1020, "height": 980},
            "font_family": font,
            "font_size": 46,
            "min_font_size": 24,
            "color": accent,
            "align": "center",
            "line_height": 1.35,
        },
    ]


def _template(
    template_id: str,
    product_id: str,
    category: dict[str, Any],
    language: str,
    variant_name: str,
    accent: str,
    background: str,
    is_invitation: bool,
    price_amount: int,
) -> dict[str, Any]:
    return {
        "template_id": template_id,
        "product_id": product_id,
        "name": f"{category['name']['en']} {variant_name}",
        "version": 1,
        "language": language,
        "category_id": category["id"],
        "canvas": {"x": 0, "y": 0, "width": 1240, "height": 1748},
        "background_asset": f"sample-data/assets/{template_id}.png",
        "preview_asset": f"/assets/previews/{template_id}.jpg",
        "fonts": [
            {
                "family": LANGUAGE_FONTS[language],
                "source": "dynamic-font-loader",
                "weight": 400,
                "language_codes": [language],
            }
        ],
        "editable_fields": _fields(is_invitation),
        "text_elements": _text_elements(language, accent, is_invitation),
        "output_formats": ["pdf", "png", "jpg"],
        "watermark": {"text": "PrintReady Preview", "opacity": 0.18, "rotation": -30, "repeat": True},
        "price": {"currency": "INR", "amount": price_amount},
        "status": "published",
        "design_tokens": {"accent": accent, "background": background},
    }


def _build_catalog() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    products: dict[str, Any] = {}
    templates: dict[str, Any] = {}
    categories: dict[str, Any] = {}
    all_categories = [(category, True) for category in INVITATION_CATEGORIES] + [(category, False) for category in EDUCATION_CATEGORIES]

    image_index = 0
    for category, is_invitation in all_categories:
        categories[category["id"]] = {"id": category["id"], "name": category["name"], "status": "published"}
        variants = INVITATION_VARIANTS if is_invitation else EDUCATION_VARIANTS
        price_amount = 9900 if is_invitation else 4900
        for language in category["primary_languages"]:
            for variant_key, variant_name, accent, background in variants:
                product_id = f"prod_{category['slug'].replace('-', '_')}_{language}_{variant_key}_001"
                template_id = f"tpl_{category['slug'].replace('-', '_')}_{language}_{variant_key}_v1"
                title = _localized_title(category["name"], variant_name, language)
                products[product_id] = {
                    "id": product_id,
                    "slug": f"{language}-{category['slug']}-{variant_key}",
                    "title": title,
                    "description": _description(variant_name, category["name"], language, is_invitation),
                    "language_codes": [language],
                    "category_id": category["id"],
                    "template_ids": [template_id],
                    "preview_image": IMAGE_POOL[image_index % len(IMAGE_POOL)],
                    "price": {"currency": "INR", "amount": price_amount},
                    "rating": round(4.5 + (image_index % 5) * 0.08, 1),
                    "review_count": 12 + image_index,
                    "sales_count": 35 + image_index * 7,
                    "status": "published",
                    "search_keywords": sorted(set([language, variant_key, variant_name.lower(), *category["keywords"], *category["name"].values()])),
                }
                templates[template_id] = _template(
                    template_id=template_id,
                    product_id=product_id,
                    category=category,
                    language=language,
                    variant_name=variant_name,
                    accent=accent,
                    background=background,
                    is_invitation=is_invitation,
                    price_amount=price_amount,
                )
                image_index += 1
    return products, categories, templates


PRODUCTS, CATEGORIES, TEMPLATES = _build_catalog()

