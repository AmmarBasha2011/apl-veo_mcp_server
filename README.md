# مكتبة veo_mcp_server للغة APL

مكتبة veo_mcp_server للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `veo_mcp_server`.

## التثبيت

```
عمار مكتبة تحميل veo_mcp_server
```

أو من داخل مشروعك:

```apl
استورد veo_mcp_server
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `veo_mcp_server`، فلازم تكون متسطبة:

```
pip install veo-mcp-server
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 17، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيو_مكب_سيرفير_سيرفير_VEO_كلينت_ماناجير` | `veo_mcp_server.server.VEOClientManager` | دالة |
| `فيو_مكب_سيرفير_سيرفير_VEO_كلينت_ماناجير_دوّر` | `veo_mcp_server.server.VEOClientManager.rotate` | دالة |
| `فيو_مكب_سيرفير_سيرفير_VEO_كلينت_ماناجير_ريسيت` | `veo_mcp_server.server.VEOClientManager.reset` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_ابي_ستاتوس` | `veo_mcp_server.server.veo_api_status` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_بريسينج_معلومات` | `veo_mcp_server.server.veo_pricing_info` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_تشيك_جوب` | `veo_mcp_server.server.veo_check_job` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_جينيرات_فيديو` | `veo_mcp_server.server.veo_generate_video` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_شو_اوتبوت_إحصاءات` | `veo_mcp_server.server.veo_show_output_stats` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_قائمة_جوبس` | `veo_mcp_server.server.veo_list_jobs` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_مدّد_فيديو` | `veo_mcp_server.server.veo_extend_video` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_يماج_إلى_فيديو` | `veo_mcp_server.server.veo_image_to_video` | دالة |
| `فيو_مكب_سيرفير_سيرفير_فيو_ينتيربولات_فيديو` | `veo_mcp_server.server.veo_interpolate_video` | دالة |
| `فيو_مكب_سيرفير_سيرفير_مين` | `veo_mcp_server.server.main` | دالة |
| `فيو_مكب_سيرفير_كور_فاليداتيون_فاليدات_اوتبوت_مسار` | `veo_mcp_server.core.validation.validate_output_path` | دالة |
| `فيو_مكب_سيرفير_كور_فاليداتيون_فاليدات_فيديو_وري` | `veo_mcp_server.core.validation.validate_video_uri` | دالة |
| `فيو_مكب_سيرفير_كور_فاليداتيون_فاليدات_ملف_مسار` | `veo_mcp_server.core.validation.validate_file_path` | دالة |
| `فيو_مكب_سيرفير_كور_فاليداتيون_فاليداتيون_خطأ` | `veo_mcp_server.core.validation.ValidationError` | دالة |
| `فيو_مكب_سيرفير_سيرفير_POLL_ينتيرفال` | `veo_mcp_server.server.POLL_INTERVAL` | ثابت |
| `فيو_مكب_سيرفير_سيرفير_VIDEO_اوتبوت_DIR` | `veo_mcp_server.server.VIDEO_OUTPUT_DIR` | ثابت |
| `فيو_مكب_سيرفير_سيرفير_دونلود_MAX_ريتريس` | `veo_mcp_server.server.DOWNLOAD_MAX_RETRIES` | ثابت |
| `فيو_مكب_سيرفير_سيرفير_دونلود_RETRY_DELAY` | `veo_mcp_server.server.DOWNLOAD_RETRY_DELAY` | ثابت |
| `فيو_مكب_سيرفير_كور_فاليداتيون_MAX_IMAGE_SIZE_BYTES` | `veo_mcp_server.core.validation.MAX_IMAGE_SIZE_BYTES` | ثابت |
| `فيو_مكب_سيرفير_كور_فاليداتيون_MAX_PATH_LEN` | `veo_mcp_server.core.validation.MAX_PATH_LEN` | ثابت |
| `فيو_مكب_سيرفير_كور_فاليداتيون_MAX_URI_LEN` | `veo_mcp_server.core.validation.MAX_URI_LEN` | ثابت |
