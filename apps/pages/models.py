from django.db import models


class SiteSettings(models.Model):
    """Singleton model — only one row should exist. Edit via Django admin."""

    # About page
    vision          = models.TextField(default='To be a centre of excellence that nurtures well-rounded, responsible and nationally conscious citizens of Bhutan.')
    mission         = models.TextField(default='To provide holistic quality education guided by the principles of Gross National Happiness and Bhutanese values.')
    motto           = models.TextField(default='Excellence, Integrity and Service — the three pillars that define every student of Gongzin.')
    history         = models.TextField(
        default=(
            'Gongzin Ugyen Dorji Central School has been a cornerstone of education in Bhutan, shaping generations of students with strong academic foundations and deep-rooted national values.\n\n'
            'Named after the revered Ugyen Dorji, the school carries a proud legacy of excellence, producing graduates who have gone on to serve Bhutan in government, business, education and beyond.\n\n'
            'Today the school serves Classes 9 through 12, offering a rich blend of academics, co-curricular activities and character development programmes.'
        ),
        help_text='Separate paragraphs with a blank line.'
    )
    student_count   = models.PositiveIntegerField(default=500)

    # Core values (stored as | separated: "Label::Description|Label::Description")
    core_values     = models.TextField(
        default='Academic Excellence::Striving for the highest standards in learning and intellectual development.|National Identity::Celebrating and preserving Bhutanese culture, language and traditions.|Character & Service::Developing responsible, compassionate and community-minded learners.',
        help_text='Format: Label::Description separated by | (pipe).'
    )

    # Contact info
    address         = models.CharField(max_length=200, default='Gongzin, Bhutan')
    phone           = models.CharField(max_length=50,  default='+975 02 345678')
    email           = models.EmailField(default='info@gongzin.edu.bt')
    office_hours    = models.CharField(max_length=100, default='Monday – Friday: 8:00 AM – 4:00 PM')

    # Social links
    facebook_url    = models.URLField(blank=True, default='https://www.facebook.com/gongzin')
    youtube_url     = models.URLField(blank=True, default='https://www.youtube.com/gongzin')

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return 'Site Settings'

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def get_history_paragraphs(self):
        return [p.strip() for p in self.history.split('\n\n') if p.strip()]

    def get_core_values(self):
        values = []
        for entry in self.core_values.split('|'):
            parts = entry.strip().split('::')
            if len(parts) == 2:
                values.append({'label': parts[0].strip(), 'description': parts[1].strip()})
        return values


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} — {self.subject}'
