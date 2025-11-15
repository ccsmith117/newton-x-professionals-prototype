# Generated manually for sample data

from django.db import migrations


def create_sample_professionals(apps, schema_editor):
    Professional = apps.get_model('api', 'Professional')
    
    professionals_data = [
        # Direct source professionals
        {
            'full_name': 'Sarah Johnson',
            'email': 'sarah.johnson@techcorp.com',
            'phone': '(555) 123-4567',
            'job_title': 'Senior Software Engineer',
            'company_name': 'TechCorp Inc',
            'source': 'direct'
        },
        {
            'full_name': 'Michael Chen',
            'email': 'mchen@innovate.io',
            'phone': '(555) 234-5678',
            'job_title': 'CTO',
            'company_name': 'Innovate Solutions',
            'source': 'direct'
        },
        {
            'full_name': 'Emily Rodriguez',
            'email': 'emily.r@datastream.com',
            'phone': '(555) 345-6789',
            'job_title': 'Data Science Manager',
            'company_name': 'DataStream Analytics',
            'source': 'direct'
        },
        {
            'full_name': 'David Kim',
            'email': 'dkim@cloudnine.tech',
            'phone': '(555) 456-7890',
            'job_title': 'VP of Engineering',
            'company_name': 'CloudNine Technologies',
            'source': 'direct'
        },
        {
            'full_name': 'Jessica Martinez',
            'email': 'jessica.martinez@securebank.com',
            'phone': '(555) 567-8901',
            'job_title': 'Chief Information Security Officer',
            'company_name': 'SecureBank Corp',
            'source': 'direct'
        },
        {
            'full_name': 'Robert Taylor',
            'email': 'rtaylor@fintech.co',
            'phone': '(555) 678-9012',
            'job_title': 'Product Manager',
            'company_name': 'FinTech Solutions',
            'source': 'direct'
        },
        {
            'full_name': 'Amanda White',
            'email': 'awhite@healthtech.ai',
            'phone': '(555) 789-0123',
            'job_title': 'Director of AI Research',
            'company_name': 'HealthTech AI',
            'source': 'direct'
        },
        {
            'full_name': 'Christopher Lee',
            'email': 'clee@automation.pro',
            'phone': '(555) 890-1234',
            'job_title': 'Automation Architect',
            'company_name': 'AutoPro Systems',
            'source': 'direct'
        },
        {
            'full_name': 'Nicole Anderson',
            'email': 'nicole.a@retailtech.com',
            'phone': '(555) 901-2345',
            'job_title': 'Chief Technology Officer',
            'company_name': 'RetailTech Group',
            'source': 'direct'
        },
        {
            'full_name': 'James Wilson',
            'email': 'jwilson@logistics.io',
            'phone': '(555) 012-3456',
            'job_title': 'VP of Operations',
            'company_name': 'Logistics.io',
            'source': 'direct'
        },
        
        # Partner source professionals
        {
            'full_name': 'Lisa Thompson',
            'email': 'lthompson@consulting.co',
            'phone': '(555) 111-2222',
            'job_title': 'Senior Consultant',
            'company_name': 'Tech Consulting Partners',
            'source': 'partner'
        },
        {
            'full_name': 'Kevin Brown',
            'email': 'kbrown@advisory.com',
            'phone': '(555) 222-3333',
            'job_title': 'Principal Advisor',
            'company_name': 'Advisory Solutions',
            'source': 'partner'
        },
        {
            'full_name': 'Rachel Green',
            'email': 'rgreen@strategy.pro',
            'phone': '(555) 333-4444',
            'job_title': 'Strategy Director',
            'company_name': 'Strategy Pro LLC',
            'source': 'partner'
        },
        {
            'full_name': 'Daniel Harris',
            'email': 'dharris@consulting.group',
            'phone': '(555) 444-5555',
            'job_title': 'Managing Partner',
            'company_name': 'Consulting Group International',
            'source': 'partner'
        },
        {
            'full_name': 'Sophia Lewis',
            'email': 'slewis@techpartners.io',
            'phone': '(555) 555-6666',
            'job_title': 'Technology Advisor',
            'company_name': 'TechPartners Inc',
            'source': 'partner'
        },
        {
            'full_name': 'Matthew Clark',
            'email': 'mclark@bizadvisors.com',
            'phone': '(555) 666-7777',
            'job_title': 'Business Development Manager',
            'company_name': 'Biz Advisors',
            'source': 'partner'
        },
        {
            'full_name': 'Olivia Walker',
            'email': 'owalker@partnership.co',
            'phone': '(555) 777-8888',
            'job_title': 'Partnership Director',
            'company_name': 'Partnership Solutions',
            'source': 'partner'
        },
        {
            'full_name': 'Andrew Young',
            'email': 'ayoung@alliance.tech',
            'phone': '(555) 888-9999',
            'job_title': 'Alliance Manager',
            'company_name': 'Tech Alliance Group',
            'source': 'partner'
        },
        {
            'full_name': 'Emma King',
            'email': 'eking@strategic.partners',
            'phone': '(555) 999-0000',
            'job_title': 'Strategic Account Executive',
            'company_name': 'Strategic Partners Ltd',
            'source': 'partner'
        },
        {
            'full_name': 'Ryan Scott',
            'email': 'rscott@consultant.pro',
            'phone': '(555) 000-1111',
            'job_title': 'Lead Consultant',
            'company_name': 'Pro Consultants',
            'source': 'partner'
        },
        
        # Internal source professionals
        {
            'full_name': 'Jennifer Davis',
            'email': 'jennifer.davis@company.com',
            'phone': '(555) 121-2323',
            'job_title': 'Senior Engineer',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Thomas Moore',
            'email': 'tmoore@company.com',
            'phone': '(555) 232-3434',
            'job_title': 'Engineering Manager',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Michelle Garcia',
            'email': 'mgarcia@company.com',
            'phone': '(555) 343-4545',
            'job_title': 'Product Lead',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'William Martinez',
            'email': 'wmartinez@company.com',
            'phone': '(555) 454-5656',
            'job_title': 'Technical Architect',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Ashley Robinson',
            'email': 'arobinson@company.com',
            'phone': '(555) 565-6767',
            'job_title': 'Team Lead',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Brian Jackson',
            'email': 'bjackson@company.com',
            'phone': '(555) 676-7878',
            'job_title': 'Staff Engineer',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Samantha White',
            'email': 'swhite@company.com',
            'phone': '(555) 787-8989',
            'job_title': 'Principal Engineer',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Justin Lopez',
            'email': 'jlopez@company.com',
            'phone': '(555) 898-9090',
            'job_title': 'Director of Engineering',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Rebecca Hill',
            'email': 'rhill@company.com',
            'phone': '(555) 909-0101',
            'job_title': 'Senior Product Manager',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
        {
            'full_name': 'Patrick Allen',
            'email': 'pallen@company.com',
            'phone': '(555) 010-1212',
            'job_title': 'VP of Product',
            'company_name': 'Internal Team',
            'source': 'internal'
        },
    ]
    
    # Create all professionals
    for prof_data in professionals_data:
        Professional.objects.create(**prof_data)


def remove_sample_professionals(apps, schema_editor):
    Professional = apps.get_model('api', 'Professional')
    # Remove all professionals created by this migration
    # We'll identify them by their email domains or just clear all
    Professional.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_professionals, remove_sample_professionals),
    ]

