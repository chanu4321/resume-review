Education Scale Test Fixture

Case A — bare 10-point CGPA, no scale (should ERROR)
University of Example
Bachelor of Technology in Computer Science
CGPA: 8.34

Case B — scale stated (should be INFO only, no error)
University of Example
CGPA: 8.34/10

Case C — percentage marks (should ERROR)
Percentage: 76%

Case D — regional classification, no gloss (should WARN)
Bachelor of Engineering, First Class with Distinction

Case E — classification with gloss (should NOT warn)
Bachelor of Engineering, First Class (78/100)

Case F — normal good US GPA (should be clean)
GPA: 3.85

Case G — low US GPA (should INFO)
GPA: 3.42

Case H — too many decimals (should WARN)
GPA: 3.847

Case I — German inverted scale, stated (should INFO)
Grade: 1.7/5.0

Case J — Australian WAM (should INFO)
WAM: 78/100

Case K — bare 5-point (should ERROR)
GPA: 4.6
