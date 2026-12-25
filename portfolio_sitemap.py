"""Generate the sitemap: the landing page in all languages and all linked PDFs"""
import os
from xml.sax.saxutils import escape

from pelican import signals


def linked_files(settings):
    entries = settings["PUBLICATIONS"] + settings["PREPRINTS"] + list(settings["DOCUMENTS"].values())
    files = {entry["pdf"] for entry in entries if entry.get("pdf")}
    for name in sorted(files):
        if os.path.exists(os.path.join(settings["PATH"], "pdf", name)):
            yield name


def write_sitemap(pelican):
    settings = pelican.settings
    siteurl = settings["SITEURL"]
    main_lang = settings["DEFAULT_LANG"]

    # this is also called for the translated subsites, whose SITEURL ends with the language
    if siteurl.endswith("/" + main_lang):
        return

    languages = {main_lang: siteurl + "/"}
    for lang in settings["I18N_SUBSITES"]:
        languages[lang] = "{}/{}/".format(siteurl, lang)

    alternates = "".join(
        '<xhtml:link rel="alternate" hreflang="{}" href="{}"/>\n'.format(lang, escape(url))
        for lang, url in [*languages.items(), ("x-default", languages[main_lang])]
    )

    with open(os.path.join(pelican.output_path, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        f.write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
                ' xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
        for url in languages.values():
            f.write("<url>\n<loc>{}</loc>\n{}</url>\n".format(escape(url), alternates))
        for name in linked_files(settings):
            f.write("<url>\n<loc>{}/pdf/{}</loc>\n</url>\n".format(siteurl, escape(name)))
        f.write("</urlset>\n")


def register():
    signals.finalized.connect(write_sitemap)
