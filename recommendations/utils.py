from careers.models import CareerProfile
from courses.models import Course
from testsystem.models import UserTestResult
from skills.models import UserSkill

def generate_for_user(user):
    recs = []
    # 1) Oxirgi test natijasiga asoslangan kasb:
    latest = UserTestResult.objects.filter(user=user).order_by('-taken_at').select_related('suggested_career').first()
    if latest and latest.suggested_career:
        recs.append((latest.suggested_career, 0.7))

    # 2) Skill-larga eng ko‘p mos kasblar:
    user_skill_ids = list(UserSkill.objects.filter(user=user).values_list('skill_id', flat=True))
    if user_skill_ids:
        qs = CareerProfile.objects.filter(skills_required__in=user_skill_ids).distinct()
        for c in qs:
            need = c.skills_required.count() or 1
            match = c.skills_required.filter(id__in=user_skill_ids).count()
            score = max(0.5, match / need)  # 0.5..1.0 oralig‘i
            recs.append((c, score))

    # dublikatlarni yuqori score bilan birlashtirish
    combined = {}
    for career, s in recs:
        combined[career.id] = max(combined.get(career.id, 0), s)

    # Kurslar tanlash (foydalanuvchi skilllariga mos)
    course_qs = Course.objects.filter(skills_required__in=user_skill_ids).distinct() if user_skill_ids else Course.objects.none()

    # (career, score) -> Recommendation create
    return combined, course_qs
