"""مولّد تلقائياً — مكتبة django_q2 لـ APL.

مكتبة django_q للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_q، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_Q2_FUNCS = {
    "دجانجو_ق_كور_سيجنينج_تيميستامب_سيجنير": "django_q.core_signing.TimestampSigner",
    "دجانجو_ق_كور_سيجنينج_تيميستامب_سيجنير_ونسيجن": "django_q.core_signing.TimestampSigner.unsign",
    "دجانجو_ق_كور_سيجنينج_سيجنير": "django_q.core_signing.Signer",
    "دجانجو_ق_كور_سيجنينج_سيجنير_ونسيجن": "django_q.core_signing.Signer.unsign",
    "دجانجو_ق_كور_سيجنينج_لودس": "django_q.core_signing.loads",
    "دجانجو_ق_كويويس_شاريد_كاونتير": "django_q.queues.SharedCounter",
    "دجانجو_ق_كويويس_شاريد_كاونتير_ينكريمينت": "django_q.queues.SharedCounter.increment",
    "دجانجو_ق_كويويس_كويوي": "django_q.queues.Queue",
    "دجانجو_ق_كويويس_كويوي_بوت": "django_q.queues.Queue.put",
    "دجانجو_ق_كويويس_كويوي_جلب": "django_q.queues.Queue.get",
    "دجانجو_ق_كويويس_كويوي_قسيز": "django_q.queues.Queue.qsize",
    "دجانجو_ق_كويويس_كويوي_يمبتي": "django_q.queues.Queue.empty",
    "دجانجو_ق_ميجراتيونس_0002_اوتو_20150630_1624_ميجراتيون": "django_q.migrations.0002_auto_20150630_1624.Migration",
    "دجانجو_ق_ميجراتيونس_0003_اوتو_20150708_1326_ميجراتيون": "django_q.migrations.0003_auto_20150708_1326.Migration",
    "دجانجو_ق_ميجراتيونس_0004_اوتو_20150710_1043_ميجراتيون": "django_q.migrations.0004_auto_20150710_1043.Migration",
    "دجانجو_ق_ميجراتيونس_0005_اوتو_20150718_1506_ميجراتيون": "django_q.migrations.0005_auto_20150718_1506.Migration",
    "دجانجو_ق_ميجراتيونس_0006_اوتو_20150805_1817_ميجراتيون": "django_q.migrations.0006_auto_20150805_1817.Migration",
    "دجانجو_ق_ميجراتيونس_0007_ورمق_ميجراتيون": "django_q.migrations.0007_ormq.Migration",
    "دجانجو_ق_ميجراتيونس_0008_اوتو_20160224_1026_ميجراتيون": "django_q.migrations.0008_auto_20160224_1026.Migration",
    "دجانجو_ق_ميجراتيونس_0009_اوتو_20171009_0915_ميجراتيون": "django_q.migrations.0009_auto_20171009_0915.Migration",
    "دجانجو_ق_ميجراتيونس_0010_اوتو_20200610_0856_ميجراتيون": "django_q.migrations.0010_auto_20200610_0856.Migration",
    "دجانجو_ق_ميجراتيونس_0011_اوتو_20200628_1055_ميجراتيون": "django_q.migrations.0011_auto_20200628_1055.Migration",
    "دجانجو_ق_ميجراتيونس_0013_تاسك_محاولة_عدد_ميجراتيون": "django_q.migrations.0013_task_attempt_count.Migration",
    "دجانجو_ق_ميجراتيونس_0014_ستشيدول_كلوستير_ميجراتيون": "django_q.migrations.0014_schedule_cluster.Migration",
    "دجانجو_ق_ميجراتيونس_0015_التير_ستشيدول_ستشيدول_نوع_ميجراتيون": "django_q.migrations.0015_alter_schedule_schedule_type.Migration",
    "دجانجو_ق_ميجراتيونس_0017_تاسك_كلوستير_التير_ميجراتيون": "django_q.migrations.0017_task_cluster_alter.Migration",
    "دجانجو_ق_ميجراتيونس_0018_تاسك_سوكسيس_فهرس_ميجراتيون": "django_q.migrations.0018_task_success_index.Migration",
    "دجانجو_ق_هومانهاش_هومان_هاشير": "django_q.humanhash.HumanHasher",
    "دجانجو_ق_هومانهاش_هومان_هاشير_كومبريس": "django_q.humanhash.HumanHasher.compress",
    "دجانجو_ق_هومانهاش_هومان_هاشير_هومانيز": "django_q.humanhash.HumanHasher.humanize",
    "دجانجو_ق_هومانهاش_هومان_هاشير_ويد": "django_q.humanhash.HumanHasher.uuid",
    "دجانجو_ق_يكسيبتيونس_مهلة_استثناء": "django_q.exceptions.TimeoutException",
}

DJANGO_Q2_CONSTS = {
}

IMPORT_MODULES = ['django_q', 'django_q.core_signing', 'django_q.exceptions', 'django_q.humanhash', 'django_q.migrations.0002_auto_20150630_1624', 'django_q.migrations.0003_auto_20150708_1326', 'django_q.migrations.0004_auto_20150710_1043', 'django_q.migrations.0005_auto_20150718_1506', 'django_q.migrations.0006_auto_20150805_1817', 'django_q.migrations.0007_ormq', 'django_q.migrations.0008_auto_20160224_1026', 'django_q.migrations.0009_auto_20171009_0915', 'django_q.migrations.0010_auto_20200610_0856', 'django_q.migrations.0011_auto_20200628_1055', 'django_q.migrations.0013_task_attempt_count', 'django_q.migrations.0014_schedule_cluster', 'django_q.migrations.0015_alter_schedule_schedule_type', 'django_q.migrations.0017_task_cluster_alter', 'django_q.migrations.0018_task_success_index', 'django_q.queues']
IMPORT_CHECK = r"(?<![\w.])(?:django_q)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_Q2_HELP = [
    "# django_q2 - مكتبة django_q للغة APL",
]

_DJANGO_Q2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_q2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_Q2_CONSTS:
        return DJANGO_Q2_CONSTS[word]
    if word in DJANGO_Q2_FUNCS:
        return DJANGO_Q2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_Q2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_Q2_TOKEN.sub(_django_q2_replace, text)
