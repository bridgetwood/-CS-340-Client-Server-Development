# CS-340: Client/Server Development

## Grazioso Salvare Dashboard

This Project Two dashboard connects Python and Dash to the Austin Animal Center Outcomes data in MongoDB through the reusable CRUD module. It provides water rescue, mountain or wilderness rescue, and disaster rescue or individual tracking filters, an interactive animal records table, a breed distribution chart, a geolocation map, and a reset option.

### Portfolio code

- [ProjectTwoDashboard.ipynb](ProjectTwoDashboard.ipynb) — interactive dashboard and database connection test.
- [CRUD_Python_Module.py](CRUD_Python_Module.py) — reusable MongoDB create, read, update, and delete operations.
- [Project Two README (Word document)](CS-340%207-2%20Grazioso_Salvare_README.docx) — original project documentation, including dashboard screenshots.
- [Grazioso Salvare Logo](Grazioso%20Salvare%20Logo.png) — dashboard image asset.

To run the dashboard in the course's Codio/Jupyter environment, place the notebook, CRUD module, and Grazioso Salvare Logo.png in the same directory. Open the notebook and run the dashboard cell with the MongoDB service available. Enter the course database password when prompted; the published notebook does not store a password.


## Grazioso Salvare — Project Two Portfolio Reflection

### How do you write programs that are maintainable, readable, and adaptable?

I approach programming by breaking larger tasks into smaller, reusable components, using descriptive variable and function names, and documenting important parts of the code. The CRUD Python module from Project One provided a separate layer for communicating with MongoDB, which allowed the Project Two dashboard to retrieve data without repeating database connection and query logic in each widget. This separation makes the application easier to read, troubleshoot, test, and modify because changes to database operations can be made in one place. In the future, I could adapt the CRUD module for inventory systems, other animal shelter applications, or additional dashboards by changing the database configuration and queries while keeping the same basic create, read, update, and delete functionality.

### How do you approach a problem as a computer scientist?

I begin by identifying the client's requirements and breaking the problem into manageable steps. For Grazioso Salvare, the main goal was to help identify dogs that could be suitable for different types of search-and-rescue training. This required understanding the shelter data, translating the rescue criteria into MongoDB queries, and connecting the database to a dashboard that could present relevant information to users. Unlike assignments focused on individual algorithms or isolated programming tasks, this project required multiple components to work together as a client/server application while meeting a specific business need. In future database projects, I would clarify the client's requirements, examine the available data, design the database and indexes around expected queries, apply appropriate authentication, and test both database operations and the user interface. I would also document the implementation so that other developers can maintain and expand it.

### What do computer scientists do, and why does it matter?

Computer scientists use problem-solving, programming, and data analysis to create reliable technology that addresses real-world needs. Their work matters because well-designed software can reduce manual tasks, improve access to information, and support better decisions. For a company like Grazioso Salvare, a database-driven dashboard can make it easier to filter shelter records according to factors such as breed, age, and rescue suitability. Instead of manually reviewing large amounts of data, staff can focus their time on evaluating promising candidates for training. This project demonstrates how connecting a database to an accessible user interface can help an organization work more efficiently and make informed decisions that support its mission.
