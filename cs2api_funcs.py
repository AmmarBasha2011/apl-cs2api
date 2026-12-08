"""مولّد تلقائياً — مكتبة cs2api لـ APL.

مكتبة cs2api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cs2api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CS2API_FUNCS = {
    "كس_2_ابي_CS2": "cs2api.CS2",
    "كس_2_ابي_CS2_أغلق": "cs2api.CS2.close",
    "كس_2_ابي_CS2_جلب_بلير_إحصاءات": "cs2api.CS2.get_player_stats",
    "كس_2_ابي_CS2_جلب_بلير_ترانسفيرس": "cs2api.CS2.get_player_transfers",
    "كس_2_ابي_CS2_جلب_بلير_ديتيلس": "cs2api.CS2.get_player_details",
    "كس_2_ابي_CS2_جلب_بلير_مطابقات": "cs2api.CS2.get_player_matches",
    "كس_2_ابي_CS2_جلب_توديس_مطابقات": "cs2api.CS2.get_todays_matches",
    "كس_2_ابي_CS2_جلب_تيم_إحصاءات": "cs2api.CS2.get_team_stats",
    "كس_2_ابي_CS2_جلب_تيم_بيانات": "cs2api.CS2.get_team_data",
    "كس_2_ابي_CS2_جلب_تيم_ترانسفيرس": "cs2api.CS2.get_team_transfers",
    "كس_2_ابي_CS2_جلب_تيم_مطابقات": "cs2api.CS2.get_team_matches",
    "كس_2_ابي_CS2_جلب_تيم_نيوس": "cs2api.CS2.get_team_news",
    "كس_2_ابي_CS2_جلب_تيم_وبكومينج_مطابقات": "cs2api.CS2.get_team_upcoming_matches",
    "كس_2_ابي_CS2_جلب_طابق_ديتيلس": "cs2api.CS2.get_match_details",
    "كس_2_ابي_CS2_جلب_ليف_طابق_سنابشوت": "cs2api.CS2.get_live_match_snapshot",
    "كس_2_ابي_CS2_جلب_ليف_مطابقات": "cs2api.CS2.get_live_matches",
    "كس_2_ابي_CS2_سيرتش_بليرس": "cs2api.CS2.search_players",
    "كس_2_ابي_CS2_سيرتش_تيمس": "cs2api.CS2.search_teams",
    "كس_2_ابي_CS2_فينيشيد": "cs2api.CS2.finished",
    "كس_2_ابي_ابي_CS_2_API_كلينت": "cs2api.api.CS2APIClient",
    "كس_2_ابي_ابي_CS_2_API_كلينت_أغلق": "cs2api.api.CS2APIClient.close",
}

CS2API_CONSTS = {
}

IMPORT_MODULES = ['cs2api', 'cs2api.api']
IMPORT_CHECK = r"(?<![\w.])(?:cs2api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CS2API_HELP = [
    "# cs2api - مكتبة cs2api للغة APL",
]

_CS2API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cs2api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CS2API_CONSTS:
        return CS2API_CONSTS[word]
    if word in CS2API_FUNCS:
        return CS2API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CS2API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CS2API_TOKEN.sub(_cs2api_replace, text)
