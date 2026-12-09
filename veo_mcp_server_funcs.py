"""مولّد تلقائياً — مكتبة veo_mcp_server لـ APL.

مكتبة veo_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية veo_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VEO_MCP_SERVER_FUNCS = {
    "فيو_مكب_سيرفير_سيرفير_VEO_كلينت_ماناجير": "veo_mcp_server.server.VEOClientManager",
    "فيو_مكب_سيرفير_سيرفير_VEO_كلينت_ماناجير_دوّر": "veo_mcp_server.server.VEOClientManager.rotate",
    "فيو_مكب_سيرفير_سيرفير_VEO_كلينت_ماناجير_ريسيت": "veo_mcp_server.server.VEOClientManager.reset",
    "فيو_مكب_سيرفير_سيرفير_فيو_ابي_ستاتوس": "veo_mcp_server.server.veo_api_status",
    "فيو_مكب_سيرفير_سيرفير_فيو_بريسينج_معلومات": "veo_mcp_server.server.veo_pricing_info",
    "فيو_مكب_سيرفير_سيرفير_فيو_تشيك_جوب": "veo_mcp_server.server.veo_check_job",
    "فيو_مكب_سيرفير_سيرفير_فيو_جينيرات_فيديو": "veo_mcp_server.server.veo_generate_video",
    "فيو_مكب_سيرفير_سيرفير_فيو_شو_اوتبوت_إحصاءات": "veo_mcp_server.server.veo_show_output_stats",
    "فيو_مكب_سيرفير_سيرفير_فيو_قائمة_جوبس": "veo_mcp_server.server.veo_list_jobs",
    "فيو_مكب_سيرفير_سيرفير_فيو_مدّد_فيديو": "veo_mcp_server.server.veo_extend_video",
    "فيو_مكب_سيرفير_سيرفير_فيو_يماج_إلى_فيديو": "veo_mcp_server.server.veo_image_to_video",
    "فيو_مكب_سيرفير_سيرفير_فيو_ينتيربولات_فيديو": "veo_mcp_server.server.veo_interpolate_video",
    "فيو_مكب_سيرفير_سيرفير_مين": "veo_mcp_server.server.main",
    "فيو_مكب_سيرفير_كور_فاليداتيون_فاليدات_اوتبوت_مسار": "veo_mcp_server.core.validation.validate_output_path",
    "فيو_مكب_سيرفير_كور_فاليداتيون_فاليدات_فيديو_وري": "veo_mcp_server.core.validation.validate_video_uri",
    "فيو_مكب_سيرفير_كور_فاليداتيون_فاليدات_ملف_مسار": "veo_mcp_server.core.validation.validate_file_path",
    "فيو_مكب_سيرفير_كور_فاليداتيون_فاليداتيون_خطأ": "veo_mcp_server.core.validation.ValidationError",
}

VEO_MCP_SERVER_CONSTS = {
    "فيو_مكب_سيرفير_سيرفير_POLL_ينتيرفال": "veo_mcp_server.server.POLL_INTERVAL",
    "فيو_مكب_سيرفير_سيرفير_VIDEO_اوتبوت_DIR": "veo_mcp_server.server.VIDEO_OUTPUT_DIR",
    "فيو_مكب_سيرفير_سيرفير_دونلود_MAX_ريتريس": "veo_mcp_server.server.DOWNLOAD_MAX_RETRIES",
    "فيو_مكب_سيرفير_سيرفير_دونلود_RETRY_DELAY": "veo_mcp_server.server.DOWNLOAD_RETRY_DELAY",
    "فيو_مكب_سيرفير_كور_فاليداتيون_MAX_IMAGE_SIZE_BYTES": "veo_mcp_server.core.validation.MAX_IMAGE_SIZE_BYTES",
    "فيو_مكب_سيرفير_كور_فاليداتيون_MAX_PATH_LEN": "veo_mcp_server.core.validation.MAX_PATH_LEN",
    "فيو_مكب_سيرفير_كور_فاليداتيون_MAX_URI_LEN": "veo_mcp_server.core.validation.MAX_URI_LEN",
}

IMPORT_MODULES = ['veo_mcp_server', 'veo_mcp_server.core.validation', 'veo_mcp_server.server']
IMPORT_CHECK = r"(?<![\w.])(?:veo_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VEO_MCP_SERVER_HELP = [
    "# veo_mcp_server - مكتبة veo_mcp_server للغة APL",
]

_VEO_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _veo_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VEO_MCP_SERVER_CONSTS:
        return VEO_MCP_SERVER_CONSTS[word]
    if word in VEO_MCP_SERVER_FUNCS:
        return VEO_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VEO_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VEO_MCP_SERVER_TOKEN.sub(_veo_mcp_server_replace, text)
