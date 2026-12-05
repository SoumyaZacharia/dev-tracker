# dev-tracker
  Created a Django project to log github issues. App can create reporters and issues. 
  Used Django REST Framework APIViews and serializers to separate HTTP handling, input validation, and response serialization from business logic.
  Used OOP with specialized Issue classes for priority based behaviour and JSON file storage.

## API List 
### Reporter endpoints

* POST  /api/reporters/  —  Create a new reporter
* GET  /api/reporters/  —  Get all reporters
* GET  /api/reporters/?id=1  —  Get a single reporter by ID

### Issue endpoints

* POST  /api/issues/  —  Create a new issue
* GET  /api/issues/  —  Get all issues
* GET  /api/issues/?id=1  —  Get a single issue by ID
* GET  /api/issues/?status=open  —  Get all issues filtered by status



To run the project
python manage.py runserver

#### Create Reporter
<img width="1345" height="858" alt="image" src="https://github.com/user-attachments/assets/d8109e4e-4c84-4b1f-8c31-c81105cbd60c" />

#### Get reporters 
<img width="1300" height="819" alt="image" src="https://github.com/user-attachments/assets/d359f587-d0d3-497d-ba8f-90b1c0f547f9" />


#### Creating an issue
<img width="1383" height="814" alt="image" src="https://github.com/user-attachments/assets/dd739ab6-aa9a-47fc-ab2f-11deee154485" />

#### Empty title during POST issue 
<img width="1319" height="757" alt="image" src="https://github.com/user-attachments/assets/044273c7-69c9-43cb-bd65-5bd595530e85" />

#### Get all issues 
<img width="1383" height="814" alt="image" src="https://github.com/user-attachments/assets/15127d3f-d4e7-46f3-8669-78a3346cf7d3" />

#### Get Issues by id
<img width="817" height="586" alt="image" src="https://github.com/user-attachments/assets/8ff7d041-2b55-48fa-86b0-bfbf0b23eedd" />

#### Filter by status
<img width="1235" height="784" alt="image" src="https://github.com/user-attachments/assets/368d47b7-00ee-4dcb-b5fe-2eba47239202" />

#### accessing reporters by invalid id 
<img width="1177" height="784" alt="image" src="https://github.com/user-attachments/assets/0ed419ac-202f-4790-ab3b-7b117a6bf2d7" />




