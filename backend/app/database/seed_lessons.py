
from app.database.connection import SessionLocal
from app.database.init_db import initialize_database
from app.models.learning import Skill, Lesson


LESSONS = {
    "html-fundamentals": [
        {
            "title": "Introduction to HTML",
            "content": """
# Introduction to HTML

HTML stands for HyperText Markup Language.

It is the standard language used to structure content on web pages.

## What does HTML do?

HTML defines the structure of a webpage, including:
- Headings
- Paragraphs
- Images
- Links
- Lists
- Forms

## Understanding HTML elements

An HTML element usually consists of an opening tag, content and a closing tag.

Example:

<h1>Welcome to CodeTutor</h1>

Here:
- <h1> is the opening tag.
- Welcome to CodeTutor is the content.
- </h1> is the closing tag.

## Your first HTML page

<!DOCTYPE html>
<html>
<head>
    <title>My First Page</title>
</head>
<body>
    <h1>Hello World!</h1>
    <p>This is my first webpage.</p>
</body>
</html>

## Remember

HTML provides structure. CSS controls presentation, while JavaScript adds interactivity.
"""
        },
        {
            "title": "HTML Document Structure",
            "content": """
# HTML Document Structure

Every standard HTML document follows a basic structure.

## Main elements

1. <!DOCTYPE html>
   Declares that the document uses HTML5.

2. <html>
   The root element of the document.

3. <head>
   Contains metadata and information about the webpage.

4. <title>
   Defines the title shown in the browser tab.

5. <body>
   Contains the visible webpage content.

## Example

<!DOCTYPE html>
<html>
<head>
    <title>My Website</title>
</head>
<body>
    <h1>About Me</h1>
    <p>Welcome to my website.</p>
</body>
</html>

## Important distinction

The head contains document information.
The body contains the content displayed on the webpage.
"""
        },
    ],

    "html-text-links": [
        {
            "title": "HTML Headings and Paragraphs",
            "content": """
# HTML Headings and Paragraphs

HTML provides elements for organizing text.

## Headings

HTML has six heading levels:

<h1>Main Heading</h1>
<h2>Subheading</h2>
<h3>Smaller Heading</h3>

The heading levels continue up to h6.

<h1> is the highest-level heading, while <h6> is the lowest-level heading.

## Paragraphs

The <p> element defines a paragraph.

<p>This is a paragraph of text.</p>

## Line breaks

The <br> element creates a line break.

Example:

<p>Hello<br>World</p>

## Remember

Use headings to organize your content logically, not just to make text larger.
"""
        },
        {
            "title": "HTML Links and Images",
            "content": """
# HTML Links and Images

HTML allows you to connect webpages and display images.

## Creating hyperlinks

Use the <a> element to create a hyperlink.

<a href="https://example.com">Visit Example</a>

The href attribute specifies the destination.

## Opening a link in a new tab

<a href="https://example.com" target="_blank">
    Open Example
</a>

## Adding images

Use the <img> element.

<img src="photo.jpg" alt="A beautiful landscape">

Important attributes:

- src: Specifies the image location.
- alt: Provides alternative text describing the image.

## Remember

The <a> element creates links, while <img> displays images.
The <img> element is a void element and does not need a closing tag.
"""
        },
    ],

    "html-lists-forms": [
        {
            "title": "HTML Lists",
            "content": """
# HTML Lists

HTML supports different types of lists.

## Unordered lists

An unordered list uses bullet points.

<ul>
    <li>HTML</li>
    <li>CSS</li>
    <li>JavaScript</li>
</ul>

## Ordered lists

An ordered list uses numbers by default.

<ol>
    <li>Learn HTML</li>
    <li>Learn CSS</li>
    <li>Learn JavaScript</li>
</ol>

## List elements

- <ul>: Creates an unordered list.
- <ol>: Creates an ordered list.
- <li>: Defines an individual list item.

## Remember

Use ordered lists when sequence matters and unordered lists when the order is not important.
"""
        },
        {
            "title": "HTML Forms and Input Elements",
            "content": """
# HTML Forms and Input Elements

Forms collect information from users.

## Creating a form

<form>
    <label for="username">Username:</label>
    <input type="text" id="username" name="username">

    <button type="submit">Submit</button>
</form>

## Common input types

- text: Accepts text.
- email: Accepts an email address.
- password: Hides entered characters.
- number: Accepts numeric input.
- checkbox: Allows selecting options.
- radio: Allows selecting one option from a group.

## Important attributes

- name: Identifies the input when form data is submitted.
- id: Identifies an element in the document.
- required: Makes an input mandatory.
- placeholder: Displays a hint inside an input.

## Remember

The <label> element helps users understand what information an input expects.
Use the label's for attribute to associate it with the input's id.
"""
        },
    ],

    "css-fundamentals": [
        {
            "title": "Introduction to CSS",
            "content": """
# Introduction to CSS

CSS stands for Cascading Style Sheets.

It controls the appearance and layout of HTML elements.

## Basic CSS syntax

selector {
    property: value;
}

Example:

p {
    color: blue;
    font-size: 18px;
}

Here:
- p is the selector.
- color is a property.
- blue is its value.

## Three ways to add CSS

1. Inline CSS: Written directly inside an HTML element.
2. Internal CSS: Written inside a <style> element.
3. External CSS: Written in a separate .css file.

## External CSS example

<link rel="stylesheet" href="style.css">

External stylesheets are generally preferred for organizing larger projects.
"""
        },
        {
            "title": "CSS Selectors, Classes and IDs",
            "content": """
# CSS Selectors, Classes and IDs

CSS selectors identify which HTML elements should receive styles.

## Element selector

p {
    color: blue;
}

This selects all paragraph elements.

## Class selector

.highlight {
    background-color: yellow;
}

HTML example:

<p class="highlight">Important information</p>

A class begins with a dot (.) in CSS.

## ID selector

#header {
    color: red;
}

HTML example:

<h1 id="header">Welcome</h1>

An ID begins with # in CSS.

## Remember

- Element selector: Selects elements by tag name.
- Class selector: Selects elements using a class.
- ID selector: Selects an element using its ID.

Classes can be reused on multiple elements. An ID should be unique within a page.
"""
        },
    ],

    "css-styling-box-model": [
        {
            "title": "CSS Colors and Typography",
            "content": """
# CSS Colors and Typography

CSS provides properties for controlling text appearance and colors.

## Text color

h1 {
    color: blue;
}

## Background color

body {
    background-color: lightgray;
}

## Font size

p {
    font-size: 18px;
}

## Font family

body {
    font-family: Arial, sans-serif;
}

## Font weight

h1 {
    font-weight: bold;
}

## Text alignment

p {
    text-align: center;
}

## Remember

CSS styling properties control how text and other elements look on a webpage.
"""
        },
        {
            "title": "Understanding the CSS Box Model",
            "content": """
# Understanding the CSS Box Model

Every HTML element is represented as a rectangular box.

The CSS box model has four parts:

1. Content: The actual text or image.
2. Padding: Space between the content and border.
3. Border: Surrounds the padding and content.
4. Margin: Space outside the border.

## Example

.box {
    width: 200px;
    padding: 20px;
    border: 5px solid black;
    margin: 10px;
}

## Understanding the difference

Padding creates space inside an element's border.

Margin creates space outside an element's border.

## box-sizing

* {
    box-sizing: border-box;
}

With border-box, the declared width includes content, padding and border.

## Remember

Understanding the box model is essential for controlling spacing and sizing in CSS layouts.
"""
        },
    ],

    "css-layout-positioning": [
        {
            "title": "CSS Display Property",
            "content": """
# CSS Display Property

The display property controls how an element participates in page layout.

## Common display values

1. block
   Starts on a new line and normally takes the available width.

2. inline
   Flows within text and does not normally start a new line.

3. inline-block
   Flows inline but allows width and height to be set.

4. none
   Hides the element and removes it from the layout.

## Example

.block {
    display: block;
}

.inline {
    display: inline;
}

.hidden {
    display: none;
}

## Remember

The display property is one of the foundations of CSS layout.
"""
        },
        {
            "title": "Flexbox and CSS Positioning",
            "content": """
# Flexbox and CSS Positioning

CSS Flexbox makes it easier to arrange elements in a container.

## Creating a flex container

.container {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 20px;
}

## Important Flexbox properties

- display: flex: Activates Flexbox.
- justify-content: Controls alignment along the main axis.
- align-items: Controls alignment along the cross axis.
- flex-direction: Defines row or column direction.
- gap: Adds spacing between items.

## CSS positioning

CSS provides several position values:

- static: Default positioning.
- relative: Positioned relative to its normal position.
- absolute: Positioned relative to its nearest positioned ancestor.
- fixed: Positioned relative to the viewport.
- sticky: Switches between relative-like and fixed-like positioning as scrolling occurs.

## Example

.box {
    position: relative;
    top: 10px;
    left: 20px;
}

## Remember

Flexbox is useful for arranging elements in one dimension, while positioning controls how elements are placed.
"""
        },
    ],
}


def seed_lessons():
    initialize_database()
    db = SessionLocal()

    try:
        added = 0

        for skill_slug, lessons in LESSONS.items():
            skill = (
                db.query(Skill)
                .filter(Skill.slug == skill_slug)
                .first()
            )

            if not skill:
                print(f"Skill not found: {skill_slug}")
                continue

            for lesson_data in lessons:
                existing = (
                    db.query(Lesson)
                    .filter(
                        Lesson.skill_id == skill.id,
                        Lesson.title == lesson_data["title"]
                    )
                    .first()
                )

                if existing:
                    print(f"Already exists: {lesson_data['title']}")
                    continue

                lesson = Lesson(
                    skill_id=skill.id,
                    title=lesson_data["title"],
                    content=lesson_data["content"].strip(),
                    display_order=len(
                        db.query(Lesson)
                        .filter(Lesson.skill_id == skill.id)
                        .all()
                    ) + 1,
                    is_published=True,
                )

                db.add(lesson)
                added += 1

        db.commit()

        print(f"\nSuccessfully added {added} lessons.")
        print(f"Total lessons: {db.query(Lesson).count()}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_lessons()
