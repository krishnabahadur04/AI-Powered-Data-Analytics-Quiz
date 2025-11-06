# AI Powered Data Analytics Quiz

## Project Description
An interactive web-based quiz application focused on data analytics topics, built with Gradio. The app tests users' knowledge across key areas of data science including statistics, machine learning, SQL, Python, and data visualization.

## Project Objectives
- Create an educational tool for data analytics learning
- Provide interactive quiz experience with immediate feedback
- Cover essential data science topics comprehensively
- Implement secure API key management for future AI integration
- Build user-friendly interface with modern web technologies

## Tools Used and Their Usage

| Tool | Usage |
|------|-------|
| **Python** | Core programming language for application logic |
| **Gradio** | Web interface framework for creating interactive UI |
| **python-dotenv** | Environment variable management for secure API key storage |
| **Git** | Version control and project management |
| **Markdown** | Documentation and project presentation |

## Project Details

### 1. Initial Setup
- Created project directory structure
- Set up version control with Git
- Configured environment for secure development

### 2. Quiz Categories Implementation
```python
CATEGORIES = [
    "Statistics & Probability",
    "Data Visualization", 
    "Machine Learning",
    "SQL & Databases",
    "Python for Data Science"
]
```
- Defined 5 core data analytics categories
- Each category contains relevant questions and answers

### 3. Question Database Structure
```python
QUESTIONS = {
    "Statistics & Probability": [
        {"q": "What does p-value represent?", "opts": [...], "ans": 0},
        # More questions...
    ]
}
```
- Structured question format with multiple choice options
- Correct answer indexing for automated scoring

### 4. Interactive UI Components
- **Category Selection**: Dropdown menu for topic selection
- **Quiz Interface**: Dynamic question display with radio buttons
- **Feedback System**: Immediate response with correct answers
- **Score Tracking**: Real-time score calculation and display

### 5. Security Implementation
```
.env file created with:
OPENAI_API_KEY=your_api_key_here

.gitignore configured to exclude:
.env
__pycache__/
*.pyc
```
- Environment variables for API key protection
- Git ignore rules to prevent sensitive data exposure

### 6. Application Flow
1. User selects quiz category
2. Questions are randomly shuffled
3. User answers multiple choice questions
4. Immediate feedback provided
5. Final score displayed upon completion

## Screenshots and Features

### Main Interface
- Clean, professional design with clear navigation
- Category selection dropdown
- Start quiz button with primary styling

### Quiz Experience
- Question display with multiple choice options
- Submit button for answer confirmation
- Real-time feedback system
- Progress tracking through quiz

### Security Features
- Hidden API key management
- Environment variable configuration
- Git security with .gitignore

## Project Conclusion

### What Was Accomplished
- Successfully built a functional data analytics quiz application
- Implemented secure development practices with environment variables
- Created comprehensive question database covering key data science topics
- Developed user-friendly interface with Gradio framework
- Established proper project structure and documentation

### Key Learnings
1. **Gradio Framework**: Learned to create interactive web applications quickly with minimal code
2. **Security Best Practices**: Implemented proper API key management and git security
3. **Project Structure**: Organized code and documentation for maintainability
4. **Data Science Content**: Curated relevant questions across multiple analytics domains
5. **Environment Management**: Used python-dotenv for secure configuration handling

### Future Enhancements
- Integration with OpenAI API for dynamic question generation
- User authentication and progress tracking
- Expanded question database with difficulty levels
- Performance analytics and learning recommendations
- Mobile-responsive design improvements

This project demonstrates practical application of web development, security practices, and educational technology in the data analytics domain.
