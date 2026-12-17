# CS340-Client-Server-Development

## CS 340 Portfolio Reflection

## How do you write programs that are maintainable, readable, and adaptable?

Writing maintainable, readable, and adaptable programs requires organizing code into reusable components, following consistent naming conventions, including meaningful comments, and implementing proper error handling. During Project One, I developed a Python CRUD module that provided Create, Read, Update, and Delete functionality for a MongoDB database. By organizing these operations into the AnimalShelter class, I separated database functionality from the rest of the application. This approach made the code easier to understand, maintain, and reuse.

One of the biggest advantages of this design became apparent during Project Two, when I developed the interactive dashboard for Grazioso Salvare. Instead of rewriting the database connection and query logic, I imported the existing CRUD module and used its Read method to retrieve animal records based on different search-and-rescue criteria. This saved development time and allowed me to focus on building the dashboard's interactive features. In the future, I could reuse or adapt this module for other applications that require database operations, such as inventory management systems, customer databases, or other animal shelter applications.

## How do you approach a problem as a computer scientist?

When approaching a problem as a computer scientist, I begin by understanding the requirements, identifying the necessary components, and breaking the problem into smaller, manageable tasks. For the Grazioso Salvare project, I first considered the client's need to identify dogs suitable for different types of search-and-rescue training. I then developed MongoDB queries that filtered animal records according to specific breeds, ages, and other characteristics. After establishing the database functionality, I connected it to an interactive dashboard that allowed users to view and analyze the information.

This project differed from many of my previous programming assignments because it required me to consider how several technologies would work together to solve a real-world problem. Rather than focusing on a single program or algorithm, I had to integrate MongoDB, Python, PyMongo, Dash, and visualization components into one application. I also encountered challenges involving database authentication, dashboard callbacks, and displaying the geolocation map. Troubleshooting these issues taught me the importance of testing individual components before integrating them into the larger application. In future projects, I would continue using this approach by analyzing client requirements, designing the database structure, developing reusable components, and testing each feature before deployment.

## What do computer scientists do, and why does it matter?

Computer scientists design, develop, and improve software systems that help individuals and organizations solve problems more efficiently. Their work involves more than writing code. It also requires analyzing requirements, organizing data, developing algorithms, troubleshooting issues, and creating applications that are reliable and easy to use. These responsibilities are important because organizations increasingly depend on software to manage information and make informed decisions.

The Grazioso Salvare project demonstrated how computer science can support an organization's mission. By developing a database-connected dashboard, I created a way for the client to search animal shelter records using specific rescue-training criteria instead of manually reviewing large amounts of information. The interactive data table, breed-distribution chart, and geolocation map allow users to examine potential rescue candidates and their associated information more efficiently. This experience reinforced my understanding of how software engineering can turn raw data into useful information while improving an organization's workflow. It also helped me strengthen the technical and problem-solving skills that I can apply throughout my career in software engineering.
