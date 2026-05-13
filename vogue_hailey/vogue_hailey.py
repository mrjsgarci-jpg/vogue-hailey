"""Vogue Landing Page - Inside the Bag: W/ Spencer Mossbacher"""

import reflex as rx


# ─── State ────────────────────────────────────────────────────────────────────
class State(rx.State):
    menu_open: bool = False

    def toggle_menu(self):
        self.menu_open = not self.menu_open


# ─── Data ─────────────────────────────────────────────────────────────────────
BAG_ITEMS = [
    {"num": "1", "label": "AirPod Max\nColor: Blue", "x": "38%", "y": "12%"},
    {"num": "2", "label": "Airpods\nPro", "x": "58%", "y": "10%"},
    {"num": "3", "label": "Dior\nSunglasses", "x": "78%", "y": "12%"},
    {"num": "4", "label": "Tiny Italian\nPassport", "x": "82%", "y": "55%"},
    {"num": "5", "label": "Favorite book\nof the moment", "x": "62%", "y": "60%"},
    {"num": "6", "label": "iPad to see my\nfavorite movies", "x": "42%", "y": "72%"},
    {"num": "7", "label": "Chanel\nCame Bag", "x": "14%", "y": "52%"},
    {"num": "8", "label": "Canon\ncamera\n37k", "x": "12%", "y": "20%"},
]

VIDEOS = [
    {
        "title": "hailey bieber REVELA LO QUE GUARDA EN SU BOLSO",
        "thumb": "https://i.pinimg.com/1200x/17/5e/85/175e85bcfcf1824d35d128cbd1ec3875.jpg",
    },
    {
        "title": "CAMILA CABELLO: EN LA BOLSA",
        "thumb": "https://i.pinimg.com/1200x/61/36/8f/61368fa3f5ba70262eb78d319fe2fd82.jpg",
    },
    {
        "title": "SHARON STONE REVELA LO QUE GUARDA EN SU CARTERA",
        "thumb": "https://i.pinimg.com/1200x/12/cf/3f/12cf3fd3eeb1ee758d7af952f2db0716.jpg",
    },
    {
        "title": "ZOE SALDANA: EN LA BOLSA",
        "thumb": "https://i.pinimg.com/1200x/4b/07/24/4b07242b1ae64922d321264d096dfeda.jpg",
    },
    {
        "title": "SALMA HAYEK Y VALENTINA PALOMO PINAULT EN EL NUEVO...",
        "thumb": "https://i.pinimg.com/1200x/4f/30/e3/4f30e365d3b9d7f8c96607e91fc85e5b.jpg",
    },
]

NAV_ITEMS = ["FASHION", "BEAUTY", "CULTURE", "LIVING", "RUNWAY", "SHOPPING", "VIDEO", "VOGUE CLUB", "PHOTOVOGUE", "PODCAST"]


# ─── Components ───────────────────────────────────────────────────────────────

def nav_link(label: str) -> rx.Component:
    return rx.link(
        label,
        href="#",
        font_size="10px",
        font_weight="500",
        letter_spacing="0.12em",
        color="#1a1a1a",
        text_decoration="none",
        white_space="nowrap",
        _hover={"color": "#c8102e", "text_decoration": "underline"},
        transition="color 0.2s",
    )


def header() -> rx.Component:
    return rx.box(
        # Top subscribe bar
        rx.box(
            rx.hstack(
                rx.text(
                    rx.text.span("SUBSCRIBE TO VOGUE", font_weight="700"),
                    rx.text.span("  Limited Time Offer: Receive Two Exclusive Gifts  ", color="#555"),
                    rx.link(
                        "SUBSCRIBE",
                        href="#",
                        color="white",
                        background="#1a1a1a",
                        padding="4px 14px",
                        font_size="10px",
                        font_weight="700",
                        letter_spacing="0.1em",
                        text_decoration="none",
                        _hover={"background": "#c8102e"},
                        transition="background 0.2s",
                    ),
                    font_size="10px",
                    letter_spacing="0.05em",
                ),
                justify="center",
                width="100%",
            ),
            background="#f5f5f0",
            padding="8px 20px",
            border_bottom="1px solid #e0e0e0",
        ),
        # Main header with logo
        rx.box(
            rx.hstack(
                rx.hstack(
                    rx.link("SUBSCRIBE", href="#", font_size="10px", font_weight="600", letter_spacing="0.1em", color="#1a1a1a", text_decoration="none", _hover={"color": "#c8102e"}),
                    rx.link("SIGN IN", href="#", font_size="10px", font_weight="600", letter_spacing="0.1em", color="#1a1a1a", text_decoration="none", _hover={"color": "#c8102e"}),
                    rx.box("🔍", cursor="pointer", font_size="14px"),
                    spacing="4",
                    align="center",
                ),
                rx.heading(
                    "VOGUE",
                    font_family="'Playfair Display', 'Times New Roman', serif",
                    font_size=["32px", "52px"],
                    font_weight="400",
                    letter_spacing="0.25em",
                    color="#1a1a1a",
                    position="absolute",
                    left="50%",
                    transform="translateX(-50%)",
                ),
                rx.box(),  # spacer
                justify="between",
                align="center",
                width="100%",
                position="relative",
            ),
            padding=["12px 16px", "16px 40px"],
            border_bottom="2px solid #1a1a1a",
        ),
        # Nav bar
        rx.box(
            rx.hstack(
                *[nav_link(item) for item in NAV_ITEMS],
                spacing="5",
                justify="center",
                wrap="nowrap",
                overflow_x="auto",
                width="100%",
            ),
            padding="10px 20px",
            border_bottom="1px solid #ddd",
            overflow_x="auto",
            display=["none", "none", "block"],
        ),
        background="white",
        position="sticky",
        top="0",
        z_index="100",
        box_shadow="0 2px 8px rgba(0,0,0,0.08)",
    )


def annotation_dot(item: dict) -> rx.Component:
    return rx.box(
        # Circle with number
        rx.box(
            rx.text(item["num"], font_size="9px", font_weight="700", color="white"),
            width="18px",
            height="18px",
            background="#c8102e",
            border_radius="50%",
            display="flex",
            align_items="center",
            justify_content="center",
            box_shadow="0 2px 4px rgba(0,0,0,0.3)",
        ),
        # Label
        rx.box(
            rx.text(
                item["label"],
                font_size="9px",
                font_family="'Caveat', cursive",
                white_space="pre-line",
                line_height="1.2",
                color="#1a1a1a",
            ),
            background="rgba(255,255,255,0.92)",
            padding="3px 6px",
            border_radius="3px",
            margin_top="3px",
            box_shadow="0 1px 3px rgba(0,0,0,0.15)",
        ),
        position="absolute",
        left=item["x"],
        top=item["y"],
        display="flex",
        flex_direction="column",
        align_items="center",
        z_index="10",
        cursor="pointer",
        _hover={"transform": "scale(1.1)"},
        transition="transform 0.2s",
    )


def hero_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.text(
                "BEAUTY",
                font_size="10px",
                font_weight="700",
                letter_spacing="0.2em",
                color="#c8102e",
                margin_bottom="8px",
            ),
            rx.heading(
                "INSIDE THE BAG: W / HAILEY BIEBER",
                font_family="'Playfair Display', 'Times New Roman', serif",
                font_size=["22px", "32px"],
                font_weight="700",
                color="#1a1a1a",
                line_height="1.15",
                max_width="500px",
                margin_bottom="24px",
            ),
            padding=["0 16px", "0 40px"],
            max_width="1200px",
            margin="0 auto",
        ),
        # Interactive annotated image
        rx.box(
            rx.box(
                # Background image using unsplash fashion photo as placeholder
                rx.image(
                    src="https://i.pinimg.com/1200x/ae/92/af/ae92af9706640dd223200a1c0338aaf0.jpg",
                    width="100%",
                    height="100%",
                    object_fit="cover",
                    border_radius="2px",
                    filter="brightness(0.85)",
                ),
                # VOGUE watermark overlay
                rx.box(
                    rx.text(
                        "VOGUE",
                        font_family="'Playfair Display', serif",
                        font_size="28px",
                        font_weight="400",
                        letter_spacing="0.3em",
                        color="white",
                        opacity="0.9",
                    ),
                    position="absolute",
                    top="12px",
                    left="12px",
                    z_index="5",
                ),
                # All annotation dots
                *[annotation_dot(item) for item in BAG_ITEMS],
                position="relative",
                width="100%",
                height=["300px", "480px"],
                overflow="hidden",
                border_radius="2px",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=["0 16px", "0 40px"],
        ),
        padding_top="20px",
        padding_bottom="40px",
        background="white",
    )


def video_card(video: dict) -> rx.Component:
    return rx.box(
        rx.box(
            rx.image(
                src=video["thumb"],
                width="100%",
                height="120px",
                object_fit="cover",
            ),
            # Play button overlay
            rx.box(
                rx.box(
                    "▶",
                    font_size="16px",
                    color="white",
                ),
                position="absolute",
                top="50%",
                left="50%",
                transform="translate(-50%, -50%)",
                background="rgba(0,0,0,0.5)",
                width="36px",
                height="36px",
                border_radius="50%",
                display="flex",
                align_items="center",
                justify_content="center",
                cursor="pointer",
                _hover={"background": "rgba(200,16,46,0.8)"},
                transition="background 0.2s",
            ),
            # VOGUE badge
            rx.box(
                rx.text("VOGUE", font_size="8px", font_weight="700", color="white", letter_spacing="0.15em"),
                position="absolute",
                top="8px",
                left="8px",
                background="#c8102e",
                padding="2px 6px",
            ),
            position="relative",
            overflow="hidden",
        ),
        rx.text(
            video["title"],
            font_size="10px",
            font_weight="600",
            letter_spacing="0.06em",
            line_height="1.4",
            color="#1a1a1a",
            margin_top="8px",
            _hover={"color": "#c8102e"},
            cursor="pointer",
            transition="color 0.2s",
        ),
        flex="0 0 180px",
        cursor="pointer",
        _hover={"opacity": "0.9"},
        transition="opacity 0.2s",
    )


def videos_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.text(
                "MÁS VIDEOS",
                font_size="10px",
                font_weight="700",
                letter_spacing="0.2em",
                color="#1a1a1a",
                border_bottom="2px solid #1a1a1a",
                padding_bottom="6px",
                display="inline-block",
                margin_bottom="20px",
            ),
            rx.hstack(
                *[video_card(v) for v in VIDEOS],
                spacing="4",
                overflow_x="auto",
                padding_bottom="8px",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=["0 16px", "0 40px"],
        ),
        background="#f9f9f6",
        padding_y="32px",
        border_top="1px solid #e0e0e0",
        border_bottom="1px solid #e0e0e0",
    )


def editorial_banner() -> rx.Component:
    return rx.box(
        rx.box(
            # Hand-lettered style title
            rx.box(
                rx.text(
                    "WHAT'S INSIDE HER",
                    font_family="'Caveat', cursive",
                    font_size=["36px", "64px"],
                    font_weight="700",
                    color="#c8102e",
                    line_height="1",
                    letter_spacing="0.02em",
                ),
                rx.text(
                    "BAG? . BY VOGUE",
                    font_family="'Caveat', cursive",
                    font_size=["36px", "64px"],
                    font_weight="700",
                    color="#c8102e",
                    line_height="1",
                    letter_spacing="0.02em",
                ),
                rx.text(
                    "FEATURING • SPENCER MOSSBACHER",
                    font_family="'Caveat', cursive",
                    font_size=["18px", "28px"],
                    font_weight="400",
                    color="#1a1a1a",
                    letter_spacing="0.08em",
                    margin_top="12px",
                ),
                text_align="center",
            ),
            # Decorative stars/asterisks
            rx.text("✦", position="absolute", top="20px", left="10%", font_size="24px", color="#c8102e", opacity="0.4"),
            rx.text("✦", position="absolute", bottom="20px", right="10%", font_size="16px", color="#c8102e", opacity="0.3"),
            rx.text("@", position="absolute", bottom="30px", left="15%", font_size="28px", color="#c8102e", opacity="0.2", font_family="'Caveat', cursive"),
            rx.text("?", position="absolute", top="30px", right="15%", font_size="40px", color="#c8102e", opacity="0.2", font_family="'Caveat', cursive"),
            position="relative",
            text_align="center",
            padding=["40px 20px", "60px 40px"],
            max_width="1000px",
            margin="0 auto",
        ),
        background="white",
        border_top="1px solid #e0e0e0",
        border_bottom="1px solid #e0e0e0",
        overflow="hidden",
    )


def next_time_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                # Left - Next time
                rx.box(
                    rx.text(
                        "NEXT TIME: VOGUE BEAUTY SECRETS",
                        font_size=["14px", "18px"],
                        font_weight="700",
                        letter_spacing="0.08em",
                        font_family="'Playfair Display', serif",
                        color="#1a1a1a",
                        margin_bottom="12px",
                    ),
                    rx.text(
                        "In the most biblical sense, I am beyond repentance fame seeker, prostitute, wench vomits her mind out in the cultural sense. I just speak in future tense babes. Kiss me if offended, or else just confirm next time I wanna love you but everything I do is out of pride. My Judas is my virtue and Judas is the demon I cling to, I cling to.",
                        font_size="11px",
                        color="#555",
                        line_height="1.7",
                        max_width="280px",
                        font_style="italic",
                    ),
                    flex="1",
                ),
                # Right - Update teaser
                rx.box(
                    rx.text(
                        "SPENCER MOSSBACHER UPDATE:",
                        font_size="10px",
                        font_weight="700",
                        letter_spacing="0.15em",
                        color="#1a1a1a",
                        margin_bottom="8px",
                    ),
                    rx.image(
                        src="https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=300&q=80",
                        width="100%",
                        max_width="200px",
                        height="130px",
                        object_fit="cover",
                        border_radius="2px",
                    ),
                    flex="1",
                    text_align=["left", "right"],
                ),
                # Timeline
                rx.vstack(
                    *[rx.text(str(y), font_size="11px" if y != 2023 else "36px", font_weight="700" if y == 2023 else "400", color="#1a1a1a" if y == 2023 else "#bbb", letter_spacing="0.1em") for y in [2021, 2022, 2023, 2024, 2025, 2026, 2027]],
                    spacing="1",
                    align="center",
                ),
                align="start",
                spacing="6",
                wrap="wrap",
            ),
            rx.hstack(
                rx.box(),
                rx.link(
                    "CLICK TO SEE MORE CLIPS ABOUT",
                    href="#",
                    font_size="10px",
                    font_weight="700",
                    letter_spacing="0.1em",
                    color="#1a1a1a",
                    text_decoration="none",
                    _hover={"color": "#c8102e"},
                    transition="color 0.2s",
                ),
                justify="end",
                margin_top="16px",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=["0 16px", "0 40px"],
        ),
        background="white",
        padding_y="32px",
        border_top="1px solid #e0e0e0",
    )


def footer() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                rx.vstack(
                    rx.text("® Credits for some inspiration: @OAKXIELE", font_size="9px", color="#888"),
                    rx.text("ON PINTEREST, @AVGLERBOOK ON TWITTER,", font_size="9px", color="#888"),
                    rx.text("ALL THE REST MADE BY ME.", font_size="9px", color="#888"),
                    align="start",
                    spacing="1",
                ),
                rx.vstack(
                    rx.text("DRIVERSKETCH ON PINTEREST", font_size="9px", color="#888"),
                    rx.text("TYPECODED ON INSTAGRAM", font_size="9px", color="#888"),
                    align="end",
                    spacing="1",
                ),
                justify="between",
                width="100%",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=["0 16px", "0 40px"],
        ),
        background="#f0f0eb",
        padding_y="20px",
        border_top="2px solid #1a1a1a",
    )


# ─── Page ─────────────────────────────────────────────────────────────────────

def index() -> rx.Component:
    return rx.box(
        # Google Fonts import
        rx.html(
            '<link rel="preconnect" href="https://fonts.googleapis.com">'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Caveat:wght@400;700&display=swap" rel="stylesheet">'
        ),
        header(),
        hero_section(),
        videos_section(),
        editorial_banner(),
        next_time_section(),
        footer(),
        background="white",
        min_height="100vh",
        font_family="'Helvetica Neue', Helvetica, Arial, sans-serif",
    )


# ─── App ──────────────────────────────────────────────────────────────────────

app = rx.App(
    theme=rx.theme(
        appearance="light",
        accent_color="red",
    ),
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Caveat:wght@400;700&display=swap",
    ],
)
app.add_page(index, route="/", title="Inside the Bag: W/ Spencer Mossbacher — Vogue")