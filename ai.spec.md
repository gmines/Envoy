# Project Spec: New Client Onboarding

## Objective
- Build a web application for onboarding clients using the django framework. 
- The purpose of the app is to present users with a web form where they can fill in fields, and have the values from those field be used to populate a PDF form based on a template.
- The app should use MSAL for authentication and the identity source will be Azure Entra Id. 
- Application roles should be based on Entra users or groups. 
- The role Id can be passed as OAUTH Scope. 
- The Django Admin page for the app should allow user role management, should provide a history of celery tasks and a celery task rerun feature. 
- There should be a full audit trail of every user action, and that audit trail should be saves to a table in the postgresql database. It should be easily searchanble in the django admin for the app.
- The generated PDF should be submitted to the Adobe Sign API to initiate a signature process. The signatories should use a default list which is defined and managed in the django admin pas, but should allow overrides where the user can specify different signatories. There should also be a form field in the main client onboarding form where the client's emmail can be specified. This will be used as the main default signatory in the Adobe sign workflow.
- There needs to be callback function to resieve and store the signed pdf from Adobe's API's once all parties have signed the pdf document.
- The pdf should be persisted to a file system but that file system should be exposed to postgresql via a foreign data wrapper so that PDF's can be searched and loaded in the django app.
- There needs to be a PDF viwer frame available so that users who search for and open a PDF can view the contents in the webframe instead of having to download the file; There should also be a download button.

## Tech Stack
- Nginx 
- Django with MSAL
- WeasyPrint
- Celery
- Redis
- PostgreSQL

## Project Structure
- `src/` – Application source code
- `tests/` – Unit and integration tests
- `docs/` – Documentation

## Boundaries
- ✅ Always: Run tests before commits, follow naming conventions
- ⚠️ Ask first: Database schema changes, adding dependencies
- 🚫 Never: Commit secrets, edit node_modules/, modify CI config