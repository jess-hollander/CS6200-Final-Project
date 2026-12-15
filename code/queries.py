# Q1-Q10: text from the team's PDF. Q11-Q25: added to reach 25 queries (8+ fields, entry/mid/senior).
# type: skill | experience | location/schedule (used to group results in the error analysis)
# level: entry | mid | senior (the level the candidate wants)
# Filters use only the dataset's experience-level / work-type / remote fields:
#   exp_ok: allowed formatted_experience_level values (missing values are kept)
#   wt_ok:  allowed formatted_work_type values
#   remote: require remote_allowed == 1
#   either: pass if EITHER the level OR the work type matches (used for internships)
# A query with none of these has no metadata filter; its filtered run equals its unfiltered run.
ENTRY = {'Entry level', 'Associate'}
MID = {'Associate', 'Mid-Senior level'}
SENIOR = {'Mid-Senior level', 'Director'}
Q = {
 'Q1': dict(type='experience', level='entry', field='software engineering', text="new grad computer science degree, strong in Python, looking for an entry-level backend software engineering role", exp_ok={'Entry level'}),
 'Q2': dict(type='location/schedule', level='entry', field='data analytics', text="recent graduate with SQL and Tableau skills seeking a remote entry-level data analyst job", exp_ok={'Entry level'}, remote=True),
 'Q3': dict(type='experience', level='mid', field='devops', text="DevOps engineer with 4 years of AWS, Terraform, and Kubernetes experience looking for a mid-level platform role", exp_ok=MID),
 'Q4': dict(type='location/schedule', level='entry', field='design', text="junior UX designer with a Figma portfolio and user research coursework, open to hybrid in Boston", exp_ok=ENTRY),
 'Q5': dict(type='skill', level='mid', field='machine learning', text="machine learning engineer with 3 years of NLP experience using PyTorch and transformer models", exp_ok=MID),
 'Q6': dict(type='skill', level='mid', field='product management', text="software engineer with 5 years of experience wanting to transition into a technical product manager role", exp_ok=MID),
 'Q7': dict(type='experience', level='entry', field='cybersecurity', text="entry-level cybersecurity analyst with Security+ certification interested in security operations center work", exp_ok={'Entry level'}),
 'Q8': dict(type='experience', level='entry', field='finance', text="finance graduate skilled in Excel financial modeling looking for an entry-level financial analyst position in New York", exp_ok={'Entry level'}),
 'Q9': dict(type='location/schedule', level='mid', field='technical writing', text="technical writer with API documentation experience looking for part-time or contract remote work", wt_ok={'Part-time', 'Contract', 'Temporary'}, remote=True),
 'Q10': dict(type='location/schedule', level='entry', field='software engineering', text="college junior seeking a summer frontend development internship using React and TypeScript", exp_ok={'Internship'}, wt_ok={'Internship'}, either=True),
 'Q11': dict(type='experience', level='senior', field='software engineering', text="senior Java backend engineer with 8 years building microservices with Spring Boot, looking for a senior or staff engineering role", exp_ok={'Mid-Senior level'}),
 'Q12': dict(type='location/schedule', level='mid', field='nursing', text="registered nurse with ICU experience looking for night shift work in Texas"),
 'Q13': dict(type='experience', level='senior', field='marketing', text="marketing manager with 7 years of B2B digital marketing experience in demand generation and HubSpot, seeking a senior marketing role", exp_ok=SENIOR),
 'Q14': dict(type='location/schedule', level='mid', field='human resources', text="HR generalist with 3 years of experience in benefits and onboarding looking for a fully remote role", exp_ok=MID, remote=True),
 'Q15': dict(type='experience', level='entry', field='mechanical engineering', text="mechanical engineering graduate with SolidWorks and CAD skills seeking an entry-level design engineer position", exp_ok={'Entry level'}),
 'Q16': dict(type='experience', level='senior', field='data science', text="senior data scientist with 8 years of experience in A/B testing, causal inference and Python, looking for a lead or principal data science role", exp_ok=SENIOR),
 'Q17': dict(type='location/schedule', level='mid', field='accounting', text="bookkeeper skilled in QuickBooks and accounts payable looking for part-time work", wt_ok={'Part-time', 'Contract', 'Temporary'}),
 'Q18': dict(type='experience', level='senior', field='engineering management', text="engineering manager with 10 years in software and 4 years leading teams, looking for a director of engineering role", exp_ok={'Director', 'Executive'}),
 'Q19': dict(type='experience', level='entry', field='sales', text="recent graduate looking for an entry-level sales development representative job at a SaaS company", exp_ok={'Entry level'}),
 'Q20': dict(type='skill', level='senior', field='accounting', text="CPA with 6 years of public accounting experience looking for a senior accountant or accounting manager position", exp_ok={'Associate', 'Mid-Senior level', 'Director'}),
 'Q21': dict(type='location/schedule', level='mid', field='mobile development', text="iOS developer with 4 years of Swift and SwiftUI experience looking for a remote mobile engineering role", exp_ok=MID, remote=True),
 'Q22': dict(type='location/schedule', level='mid', field='supply chain', text="supply chain analyst with 3 years of experience in demand planning and SAP, looking for jobs in the Chicago area", exp_ok=MID),
 'Q23': dict(type='skill', level='entry', field='clinical research', text="biology graduate with GCP training seeking an entry-level clinical research coordinator role at a hospital or research site", exp_ok=ENTRY),
 'Q24': dict(type='skill', level='senior', field='design', text="senior product designer with 7 years designing B2B SaaS products and building design systems", exp_ok={'Mid-Senior level'}),
 'Q25': dict(type='skill', level='mid', field='customer success', text="customer success manager with 4 years managing enterprise SaaS accounts, focused on renewals and onboarding", exp_ok=MID),
}


def has_filter(d):
    return any(k in d for k in ('exp_ok', 'wt_ok', 'remote'))
