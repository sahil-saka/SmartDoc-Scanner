import csv
from pathlib import Path

# Small, manually authored teaching dataset; not a benchmark or real corpus.
examples = {
'Educational': '''Students revise chapter notes before the university examination.
The teacher explains fractions using examples on the classroom board.
The syllabus lists learning outcomes and laboratory assignments for semester one.
The college library provides textbooks and study resources for students.
The lecture covers photosynthesis and the role of sunlight in plants.
Learners solve practice exercises to understand probability and statistics.
The professor distributes a worksheet on algebra and geometry.
The course includes weekly tutorials and an end semester assessment.
Students submit their practical journal to the faculty for evaluation.
The lesson describes the causes of the industrial revolution for history class.
The school timetable includes mathematics science and language periods.
The textbook contains definitions diagrams and revision questions.
The assignment requires learners to prepare a report and present it in class.
The instructor demonstrates an experiment and asks students to record observations.
The university announces the academic calendar and examination schedule for learners.
The study guide explains chemical reactions with solved questions.
The classroom activity helps pupils understand the water cycle.
The teacher assesses student understanding through a short quiz.
The laboratory manual describes experiments and their learning objectives.
The course notes contain explanations of grammar and sentence structure.''',
'News': '''The city council announced a new public transport plan on Tuesday.
Reporters interviewed residents after heavy rainfall flooded several streets.
The government held a press conference to announce new infrastructure funding.
A local newspaper reported the opening of a new public hospital.
Officials confirmed that rescue teams reached the affected village this morning.
The national election results were announced after counting votes overnight.
A sports correspondent reported the final score of the championship match.
Police issued a public statement about traffic restrictions during the festival.
The weather department warned coastal residents of an approaching storm.
Journalists reported that a new railway service began operations yesterday.
The mayor addressed reporters at the inauguration of the community park.
A news bulletin described the latest developments in the international summit.
Authorities told the media that the road would reopen on Friday.
The minister announced the policy during a televised public address.
Local residents spoke to reporters about the water shortage.
The newspaper published an update on the ongoing bridge construction.
Emergency services responded to a fire according to officials.
The news agency reported the outcome of the international peace talks.
The city administration announced changes to public bus routes at a press briefing.
A correspondent reported that crowds gathered for the annual cultural festival.''',
'Business': '''The company reviewed quarterly revenue and operating expenses.
The sales team prepared a proposal for a new corporate client.
The invoice lists product quantities unit prices and payment terms.
Management discussed the annual budget and expected profit margin.
The supplier agreement specifies delivery dates and purchase costs.
The marketing department analyzed customer demand and sales performance.
The financial statement summarizes assets liabilities and cash flow.
The board approved a new investment strategy for the company.
The purchase order requests delivery of inventory to the warehouse.
The business plan describes target customers and projected revenue.
The accounts department processed employee payroll and vendor payments.
The contract specifies commercial obligations and payment deadlines.
The retailer reviewed monthly sales and stock levels.
The audit report identifies discrepancies in company financial records.
The customer received a quotation for the proposed service package.
The sales forecast estimates quarterly income from product orders.
The company negotiated a supply contract with a distribution partner.
The balance sheet shows capital expenses and outstanding debts.
The project budget includes staffing costs and procurement estimates.
The management team reviewed profitability and approved cost reductions.''',
'Technical': '''The software application connects to a database through an API.
The algorithm sorts an array using comparisons between elements.
The server configuration specifies network ports and authentication settings.
The Python function processes input and returns a computed result.
The system documentation describes modules interfaces and dependencies.
The neural network uses convolution layers to extract image features.
The developer fixed a bug in the application source code.
The database schema contains tables primary keys and foreign keys.
The operating system allocates memory and schedules processes.
The technical manual explains installation commands and configuration files.
The application encrypts network requests using secure protocols.
The compiler translates source code into executable instructions.
The software testing report lists defects and expected outputs.
The hardware specification describes processor memory and storage capacity.
The web application uses HTTP requests to communicate with the server.
The machine learning model predicts labels from numerical features.
The network router forwards packets between connected devices.
The program uses a recursive function to traverse a binary tree.
The API documentation defines request parameters and response formats.
The engineering specification describes sensor calibration and system architecture.'''
}
with open(Path(__file__).with_name('documents.csv'), 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['text', 'category'])
    for category, lines in examples.items():
        for line in lines.splitlines():
            writer.writerow([line, category])
