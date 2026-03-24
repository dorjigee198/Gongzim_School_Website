content = """{% extends 'base/base.html' %}
{% load static %}

{% block title %}Staff and Faculty  Gongzin Ugyen Dorji Central School{% endblock %}

{% block extra_css %}
<link rel="stylesheet" href="{% static 'css/staff.css' %}">
{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <h1>Staff and Faculty</h1>
        <nav aria-label="breadcrumb">
            <ol class="breadcrumb mb-0 mt-2">
                <li class="breadcrumb-item"><a href="/">Home</a></li>
                <li class="breadcrumb-item active">Staff and Faculty</li>
            </ol>
        </nav>
    </div>
</section>

<section class="section-pad">
    <div class="container">
        <div class="text-center mb-5">
            <div class="title-line mx-auto"></div>
            <h2 class="section-title">School Leadership</h2>
            <p class="section-subtitle">Guiding our school with experience and vision</p>
        </div>
        <div class="row justify-content-center g-4 mb-5">
            {% if principal %}
            <div class="col-md-4">
                <div class="staff-card leadership">
                    <div class="staff-photo">
                        {% if principal.photo %}
                        <img src="{{ principal.photo.url }}" alt="{{ principal.full_name }}">
                        {% else %}
                        <i class="bi bi-person-fill"></i>
                        {% endif %}
                    </div>
                    <div class="staff-info">
                        <h5>{{ principal.full_name }}</h5>
                        <span class="staff-role principal">Principal</span>
                        <p class="staff-dept">School Administration</p>
                    </div>
                </div>
            </div>
            {% endif %}
            {% if vp %}
            <div class="col-md-4">
                <div class="staff-card leadership">
                    <div class="staff-photo">
                        {% if vp.photo %}
                        <img src="{{ vp.photo.url }}" alt="{{ vp.full_name }}">
                        {% else %}
                        <i class="bi bi-person-fill"></i>
                        {% endif %}
                    </div>
                    <div class="staff-info">
                        <h5>{{ vp.full_name }}</h5>
                        <span class="staff-role vp">Vice Principal</span>
                        <p class="staff-dept">School Administration</p>
                    </div>
                </div>
            </div>
            {% endif %}
        </div>
        <div class="text-center mb-5">
            <div class="title-line mx-auto"></div>
            <h2 class="section-title">Teaching Staff</h2>
            <p class="section-subtitle">Our dedicated team of educators</p>
        </div>
        <div class="row g-4">
            {% for member in staff %}
            <div class="col-6 col-md-4 col-lg-3">
                <div class="staff-card">
                    <div class="staff-photo">
                        {% if member.photo %}
                        <img src="{{ member.photo.url }}" alt="{{ member.full_name }}">
                        {% else %}
                        <i class="bi bi-person-fill"></i>
                        {% endif %}
                    </div>
                    <div class="staff-info">
                        <h5>{{ member.full_name }}</h5>
                        <span class="staff-role teacher">Teacher</span>
                        <p class="staff-dept">{{ member.subjects }}</p>
                        {% if member.email %}
                        <div class="staff-contact">
                            <a href="mailto:{{ member.email }}">
                                <i class="bi bi-envelope-fill"></i>
                            </a>
                        </div>
                        {% endif %}
                    </div>
                </div>
            </div>
            {% empty %}
            <div class="col-12">
                <div class="empty-state">
                    <i class="bi bi-people"></i>
                    <h5>No staff profiles added yet</h5>
                    <p>Staff profiles will appear here once added by the admin.</p>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</section>

{% endblock %}"""

with open("templates/staff/staff_list.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Done!")
