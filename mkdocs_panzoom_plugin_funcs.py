"""مولّد تلقائياً — مكتبة mkdocs_panzoom_plugin لـ APL.

مكتبة mkdocs_panzoom_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_panzoom_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_PANZOOM_PLUGIN_FUNCS = {
    "مكدوكس_بانزوم_بلوجين_استثناء_استثناء": "mkdocs_panzoom_plugin.exclude.exclude",
    "مكدوكس_بانزوم_بلوجين_استثناء_تضمين": "mkdocs_panzoom_plugin.exclude.include",
    "مكدوكس_بانزوم_بلوجين_استثناء_مطابقات_نيكس_مسار": "mkdocs_panzoom_plugin.exclude.matches_nix_path",
    "مكدوكس_بانزوم_بلوجين_بانزوم_بوكس_إنشاء_بانزوم_بوكس": "mkdocs_panzoom_plugin.panzoom_box.create_panzoom_box",
    "مكدوكس_بانزوم_بلوجين_بانزوم_بوكس_إنشاء_معلومات_بوكس": "mkdocs_panzoom_plugin.panzoom_box.create_info_box",
    "مكدوكس_بانزوم_بلوجين_بلوجين_بان_زوم_بلوجين": "mkdocs_panzoom_plugin.plugin.PanZoomPlugin",
    "مكدوكس_بانزوم_بلوجين_بلوجين_بان_زوم_بلوجين_عند_إعداد": "mkdocs_panzoom_plugin.plugin.PanZoomPlugin.on_config",
    "مكدوكس_بانزوم_بلوجين_بلوجين_بان_زوم_بلوجين_عند_بوست_باج": "mkdocs_panzoom_plugin.plugin.PanZoomPlugin.on_post_page",
    "مكدوكس_بانزوم_بلوجين_بلوجين_بان_زوم_بلوجين_عند_بوست_بويلد": "mkdocs_panzoom_plugin.plugin.PanZoomPlugin.on_post_build",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_HTML_CLASS": "mkdocs_panzoom_plugin.markdown_extension.HTML_CLASS",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_ID": "mkdocs_panzoom_plugin.markdown_extension.ID",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_TAG": "mkdocs_panzoom_plugin.markdown_extension.TAG",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_بان_زوم_بوستبروسيسور": "mkdocs_panzoom_plugin.markdown_extension.PanZoomPostprocessor",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_بان_زوم_بوستبروسيسور_شغّل": "mkdocs_panzoom_plugin.markdown_extension.PanZoomPostprocessor.run",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_بان_زوم_يكستينسيون": "mkdocs_panzoom_plugin.markdown_extension.PanZoomExtension",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_بان_زوم_يكستينسيون_مدّد_ماركدون": "mkdocs_panzoom_plugin.markdown_extension.PanZoomExtension.extendMarkdown",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_ماك_يكستينسيون": "mkdocs_panzoom_plugin.markdown_extension.makeExtension",
    "مكدوكس_بانزوم_بلوجين_هتمل_باج_إنشاء_ميتا_تاجس": "mkdocs_panzoom_plugin.html_page.create_meta_tags",
}

MKDOCS_PANZOOM_PLUGIN_CONSTS = {
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_CLASS_PART1": "mkdocs_panzoom_plugin.markdown_extension.CLASS_PART1",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_CLASS_PART2": "mkdocs_panzoom_plugin.markdown_extension.CLASS_PART2",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_ID_PART1": "mkdocs_panzoom_plugin.markdown_extension.ID_PART1",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_ID_PART2": "mkdocs_panzoom_plugin.markdown_extension.ID_PART2",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_TAG_PART1": "mkdocs_panzoom_plugin.markdown_extension.TAG_PART1",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_TAG_PART2": "mkdocs_panzoom_plugin.markdown_extension.TAG_PART2",
    "مكدوكس_بانزوم_بلوجين_ماركدون_يكستينسيون_TAG_PART3": "mkdocs_panzoom_plugin.markdown_extension.TAG_PART3",
}

IMPORT_MODULES = ['mkdocs_panzoom_plugin', 'mkdocs_panzoom_plugin.exclude', 'mkdocs_panzoom_plugin.html_page', 'mkdocs_panzoom_plugin.markdown_extension', 'mkdocs_panzoom_plugin.panzoom_box', 'mkdocs_panzoom_plugin.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_panzoom_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_PANZOOM_PLUGIN_HELP = [
    "# mkdocs_panzoom_plugin - مكتبة mkdocs_panzoom_plugin للغة APL",
]

_MKDOCS_PANZOOM_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_panzoom_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_PANZOOM_PLUGIN_CONSTS:
        return MKDOCS_PANZOOM_PLUGIN_CONSTS[word]
    if word in MKDOCS_PANZOOM_PLUGIN_FUNCS:
        return MKDOCS_PANZOOM_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_PANZOOM_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_PANZOOM_PLUGIN_TOKEN.sub(_mkdocs_panzoom_plugin_replace, text)
