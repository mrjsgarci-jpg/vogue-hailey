import reflex as rx

config = rx.Config(
    app_name="vogue_hailey",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)