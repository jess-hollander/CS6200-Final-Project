# Q text from the team's PDF. Filters use only the dataset's experience-level / work-type / remote fields.
# exp_ok: allowed formatted_experience_level values (missing values are kept); wt_ok: allowed formatted_work_type; remote: require remote_allowed==1
ENTRY={'Entry level','Associate'}
MID={'Associate','Mid-Senior level'}
Q={
 'Q1':dict(type='experience',text="new grad computer science degree, strong in Python, looking for an entry-level backend software engineering role",exp_ok={'Entry level'}),
 'Q2':dict(type='location/schedule',text="recent graduate with SQL and Tableau skills seeking a remote entry-level data analyst job",exp_ok={'Entry level'},remote=True),
 'Q3':dict(type='experience',text="DevOps engineer with 4 years of AWS, Terraform, and Kubernetes experience looking for a mid-level platform role",exp_ok=MID),
 'Q4':dict(type='location/schedule',text="junior UX designer with a Figma portfolio and user research coursework, open to hybrid in Boston",exp_ok=ENTRY),
 'Q5':dict(type='skill',text="machine learning engineer with 3 years of NLP experience using PyTorch and transformer models",exp_ok=MID),
 'Q6':dict(type='skill',text="software engineer with 5 years of experience wanting to transition into a technical product manager role",exp_ok=MID),
 'Q7':dict(type='experience',text="entry-level cybersecurity analyst with Security+ certification interested in security operations center work",exp_ok={'Entry level'}),
 'Q8':dict(type='experience',text="finance graduate skilled in Excel financial modeling looking for an entry-level financial analyst position in New York",exp_ok={'Entry level'}),
 'Q9':dict(type='location/schedule',text="technical writer with API documentation experience looking for part-time or contract remote work",wt_ok={'Part-time','Contract','Temporary'},remote=True),
 'Q10':dict(type='location/schedule',text="college junior seeking a summer frontend development internship using React and TypeScript",exp_ok={'Internship'},wt_ok={'Internship'},either=True),
}
