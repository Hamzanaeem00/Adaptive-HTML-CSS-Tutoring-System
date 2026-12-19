from app.database.connection import SessionLocal
from app.database.init_db import initialize_database
from app.models.learning import Skill, Question


QUESTION_BANK = {'html-fundamentals': [{'question_text': 'What does HTML stand for?',
                        'options': {'A': 'HyperText Markup Language',
                                    'B': 'HighText Machine Language',
                                    'C': 'HyperTransfer Markup Language',
                                    'D': 'Home Tool Markup Language'},
                        'correct_answer': 'A',
                        'explanation': 'HTML stands for HyperText Markup Language. It defines the '
                                       'structure and content of webpages.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'What is the main purpose of HTML when building a '
                                              'webpage?',
                        'follow_up_answer': 'B',
                        'hint': 'Think about the three words represented by the initials H, T and '
                                'M.',
                        'follow_up_options': {'A': "A web page's visual style",
                                              'B': 'The language used to structure web content',
                                              'C': 'A programming language for databases',
                                              'D': 'A tool for transferring files'}},
                       {'question_text': 'Which element represents the root of an HTML document?',
                        'options': {'A': '<body>', 'B': '<head>', 'C': '<html>', 'D': '<main>'},
                        'correct_answer': 'C',
                        'explanation': 'The <html> element is the root element containing the '
                                       'entire HTML document.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'Which element contains both the head and body '
                                              'sections?',
                        'follow_up_answer': 'C',
                        'hint': 'Think of the outermost element that wraps the entire HTML page.',
                        'follow_up_options': {'A': '<body>',
                                              'B': '<head>',
                                              'C': '<html>',
                                              'D': '<main>'}},
                       {'question_text': 'Which declaration tells the browser that the document '
                                         'uses HTML5?',
                        'options': {'A': '<html5>',
                                    'B': '<!DOCTYPE html>',
                                    'C': '<doctype>',
                                    'D': "<version html='5'>"},
                        'correct_answer': 'B',
                        'explanation': 'The <!DOCTYPE html> declaration identifies the document as '
                                       'an HTML5 document.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'Should the DOCTYPE declaration be written inside '
                                              'the head element?',
                        'follow_up_answer': 'B',
                        'hint': 'Look for the special declaration placed at the very beginning of '
                                'an HTML document.',
                        'follow_up_options': {'A': '<html5>',
                                              'B': '<!DOCTYPE html>',
                                              'C': '<doctype>',
                                              'D': "<version html='5'>"}},
                       {'question_text': 'Which HTML element contains the visible content of a '
                                         'webpage?',
                        'options': {'A': '<head>', 'B': '<title>', 'C': '<meta>', 'D': '<body>'},
                        'correct_answer': 'D',
                        'explanation': 'The body element contains the content displayed in the '
                                       'browser window.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'Where would you place a heading that should appear '
                                              'on the webpage?',
                        'follow_up_answer': 'D',
                        'hint': 'Visible headings, paragraphs and images belong in the part of the '
                                'document rendered as page content.',
                        'follow_up_options': {'A': '<head>',
                                              'B': '<title>',
                                              'C': '<meta>',
                                              'D': '<body>'}},
                       {'question_text': 'Which element defines the title shown in the browser '
                                         'tab?',
                        'options': {'A': '<title>', 'B': '<h1>', 'C': '<header>', 'D': '<caption>'},
                        'correct_answer': 'A',
                        'explanation': 'The title element defines the document title, normally '
                                       'displayed in the browser tab.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'Where is the title element normally placed?',
                        'follow_up_answer': 'A',
                        'hint': 'The browser tab title is metadata, not a heading displayed inside '
                                'the page.',
                        'follow_up_options': {'A': '<title>',
                                              'B': '<h1>',
                                              'C': '<header>',
                                              'D': '<caption>'}},
                       {'question_text': 'What is an HTML element?',
                        'options': {'A': 'Only an opening tag',
                                    'B': 'A CSS styling rule',
                                    'C': 'A structure usually consisting of a start tag, content '
                                         'and end tag',
                                    'D': 'A browser extension'},
                        'correct_answer': 'C',
                        'explanation': 'An HTML element generally consists of an opening tag, '
                                       'content and a closing tag. Some elements are void elements '
                                       'and have no closing tag.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'In <p>Hello</p>, which part is the content?',
                        'follow_up_answer': 'B',
                        'hint': 'In the example, distinguish the tags from the text placed between '
                                'them.',
                        'follow_up_options': {'A': '<p>',
                                              'B': 'Hello',
                                              'C': '</p>',
                                              'D': 'The browser window'}},
                       {'question_text': 'Which element is used for the most important heading '
                                         'level in HTML?',
                        'options': {'A': '<heading>', 'B': '<h1>', 'C': '<h6>', 'D': '<head>'},
                        'correct_answer': 'B',
                        'explanation': 'The h1 element represents the highest-level heading in the '
                                       'standard HTML heading hierarchy.',
                        'difficulty': 'beginner',
                        'follow_up_question': 'Which element represents the lowest heading level?',
                        'follow_up_answer': 'C',
                        'hint': 'The highest heading level uses the smallest number; the lowest '
                                'uses the largest.',
                        'follow_up_options': {'A': '<heading>',
                                              'B': '<h1>',
                                              'C': '<h6>',
                                              'D': '<head>'}},
                       {'question_text': 'Which part of an HTML document normally contains '
                                         'metadata and links to stylesheets?',
                        'options': {'A': '<footer>',
                                    'B': '<body>',
                                    'C': '<section>',
                                    'D': '<head>'},
                        'correct_answer': 'D',
                        'explanation': 'The head element contains document metadata, the title and '
                                       'references to external resources such as stylesheets.',
                        'difficulty': 'intermediate',
                        'follow_up_question': 'Does the head element normally contain the main '
                                              'visible webpage content?',
                        'follow_up_answer': 'D',
                        'hint': 'Think about where the document title and stylesheet references '
                                'are declared.',
                        'follow_up_options': {'A': '<footer>',
                                              'B': '<body>',
                                              'C': '<section>',
                                              'D': '<head>'}},
                       {'question_text': 'What happens if an HTML element is nested inside another '
                                         'element?',
                        'options': {'A': 'It becomes a CSS selector',
                                    'B': 'It is automatically removed',
                                    'C': 'It becomes a child element of the outer element',
                                    'D': 'It creates a new HTML document'},
                        'correct_answer': 'C',
                        'explanation': 'Nesting means placing one element inside another, creating '
                                       'a parent-child relationship in the document structure.',
                        'difficulty': 'intermediate',
                        'follow_up_question': 'In <div><p>Hello</p></div>, which element is the '
                                              'parent?',
                        'follow_up_answer': 'C',
                        'hint': 'In the nested example, the outer element directly wraps the inner '
                                'paragraph.',
                        'follow_up_options': {'A': '<p>',
                                              'B': '<html>',
                                              'C': '<div>',
                                              'D': '<body>'}},
                       {'question_text': 'Which statement correctly describes the relationship '
                                         'between HTML and CSS?',
                        'options': {'A': 'HTML structures content, while CSS controls presentation',
                                    'B': 'HTML and CSS perform exactly the same task',
                                    'C': 'CSS creates the document structure, while HTML adds '
                                         'database records',
                                    'D': 'HTML is only used for animations'},
                        'correct_answer': 'A',
                        'explanation': 'HTML defines webpage structure and meaning, while CSS '
                                       'controls visual presentation and layout.',
                        'difficulty': 'intermediate',
                        'follow_up_question': 'If you want to change the background color of a '
                                              'webpage, which technology would you normally use?',
                        'follow_up_answer': 'B',
                        'hint': 'Separate the job of defining content structure from the job of '
                                'controlling visual appearance.',
                        'follow_up_options': {'A': 'CSS structures content and HTML styles it',
                                              'B': 'HTML structures content and CSS controls '
                                                   'presentation',
                                              'C': 'Both do exactly the same task',
                                              'D': 'HTML is only for animations'}}],
 'html-text-links': [{'question_text': 'Which HTML element is used to create a paragraph?',
                      'options': {'A': '<paragraph>', 'B': '<p>', 'C': '<text>', 'D': '<para>'},
                      'correct_answer': 'B',
                      'explanation': 'The <p> element defines a paragraph of text in HTML.',
                      'difficulty': 'beginner',
                      'follow_up_question': 'Which HTML element would you use to create two '
                                            'separate paragraphs?',
                      'follow_up_answer': 'B',
                      'hint': 'A paragraph is a block of text, and HTML has a short element name '
                              'for it.',
                      'follow_up_options': {'A': '<paragraph>',
                                            'B': '<p>',
                                            'C': '<text>',
                                            'D': '<para>'}},
                     {'question_text': 'How many heading levels are available in HTML?',
                      'options': {'A': 'Three', 'B': 'Four', 'C': 'Six', 'D': 'Eight'},
                      'correct_answer': 'C',
                      'explanation': 'HTML provides six heading levels, from <h1> to <h6>.',
                      'difficulty': 'beginner',
                      'follow_up_question': 'Which heading element represents the highest heading '
                                            'level?',
                      'follow_up_answer': 'C',
                      'hint': 'Count the heading tags from h1 through h6.',
                      'follow_up_options': {'A': 'Three', 'B': 'Four', 'C': 'Six', 'D': 'Eight'}},
                     {'question_text': 'Which element creates a line break in HTML?',
                      'options': {'A': '<break>', 'B': '<lb>', 'C': '<newline>', 'D': '<br>'},
                      'correct_answer': 'D',
                      'explanation': 'The <br> element creates a line break without starting a new '
                                     'paragraph.',
                      'difficulty': 'beginner',
                      'follow_up_question': 'Does the <br> element require a closing tag?',
                      'follow_up_answer': 'D',
                      'hint': 'This element creates a line break without starting a new paragraph.',
                      'follow_up_options': {'A': '<break>',
                                            'B': '<lb>',
                                            'C': '<newline>',
                                            'D': '<br>'}},
                     {'question_text': 'Which HTML element creates a hyperlink?',
                      'options': {'A': '<a>', 'B': '<link>', 'C': '<href>', 'D': '<url>'},
                      'correct_answer': 'A',
                      'explanation': 'The <a> element, also called the anchor element, creates '
                                     'hyperlinks.',
                      'difficulty': 'beginner',
                      'follow_up_question': 'What is the HTML element used to create a clickable '
                                            'link?',
                      'follow_up_answer': 'A',
                      'hint': 'The clickable link element is called the anchor element.',
                      'follow_up_options': {'A': '<a>',
                                            'B': '<link>',
                                            'C': '<href>',
                                            'D': '<url>'}},
                     {'question_text': 'Which attribute specifies the destination of a hyperlink?',
                      'options': {'A': 'src', 'B': 'href', 'C': 'target', 'D': 'alt'},
                      'correct_answer': 'B',
                      'explanation': 'The href attribute specifies the URL or destination of a '
                                     'hyperlink.',
                      'difficulty': 'beginner',
                      'follow_up_question': "In <a href='https://example.com'>Visit</a>, what does "
                                            'href specify?',
                      'follow_up_answer': 'B',
                      'hint': 'The destination attribute name is short and begins with the letter '
                              'h.',
                      'follow_up_options': {'A': 'src', 'B': 'href', 'C': 'target', 'D': 'alt'}},
                     {'question_text': 'Which attribute makes a link open in a new browsing '
                                       'context?',
                      'options': {'A': 'new',
                                  'B': 'href',
                                  'C': "target='_blank'",
                                  'D': "open='new'"},
                      'correct_answer': 'C',
                      'explanation': "The target='_blank' attribute requests that a link opens in "
                                     'a new tab or browsing context.',
                      'difficulty': 'intermediate',
                      'follow_up_question': 'Which target value is commonly used to open a link in '
                                            'a new tab?',
                      'follow_up_answer': 'C',
                      'hint': 'The target value used to request a new tab is written with an '
                              'underscore.',
                      'follow_up_options': {'A': 'new',
                                            'B': 'href',
                                            'C': '_blank',
                                            'D': "open='new'"}},
                     {'question_text': 'Which HTML element is used to display an image?',
                      'options': {'A': '<picture>', 'B': '<image>', 'C': '<photo>', 'D': '<img>'},
                      'correct_answer': 'D',
                      'explanation': 'The <img> element embeds an image in an HTML document.',
                      'difficulty': 'beginner',
                      'follow_up_question': 'Which attribute specifies the image file location?',
                      'follow_up_answer': 'D',
                      'hint': 'The image element is abbreviated; it is not named after the word '
                              'photo.',
                      'follow_up_options': {'A': '<picture>',
                                            'B': '<image>',
                                            'C': '<photo>',
                                            'D': '<img>'}},
                     {'question_text': 'What is the purpose of the alt attribute in an image?',
                      'options': {'A': 'To provide alternative text describing the image',
                                  'B': 'To change the image width',
                                  'C': 'To create a hyperlink',
                                  'D': 'To change the image background'},
                      'correct_answer': 'A',
                      'explanation': 'The alt attribute provides alternative text that can be used '
                                     'by screen readers and when an image cannot be displayed.',
                      'difficulty': 'intermediate',
                      'follow_up_question': 'Why is alternative text important for accessibility?',
                      'follow_up_answer': 'A',
                      'hint': "Alternative text communicates the image's meaning when it cannot be "
                              'seen.',
                      'follow_up_options': {'A': 'To describe the image in text',
                                            'B': 'To change the image width',
                                            'C': 'To create a hyperlink',
                                            'D': 'To change the image background'}},
                     {'question_text': 'Which statement about the <img> element is correct?',
                      'options': {'A': 'It must always contain a closing </img> tag',
                                  'B': 'It is a void element and does not have a closing tag',
                                  'C': 'It can only display PNG images',
                                  'D': 'It must be placed inside the head element'},
                      'correct_answer': 'B',
                      'explanation': 'The <img> element is a void element. It does not have a '
                                     'closing tag.',
                      'difficulty': 'intermediate',
                      'follow_up_question': 'Can you write a separate closing </img> tag in '
                                            'standard HTML?',
                      'follow_up_answer': 'B',
                      'hint': 'Void elements do not wrap content and do not have a separate '
                              'closing tag.',
                      'follow_up_options': {'A': 'Yes, it needs </img>',
                                            'B': 'No, img is a void element',
                                            'C': 'Only PNG images need a closing tag',
                                            'D': 'It belongs only in head'}},
                     {'question_text': 'Which HTML code correctly creates a link to example.com?',
                      'options': {'A': '<a>https://example.com</a>',
                                  'B': "<href='https://example.com'>Example</href>",
                                  'C': "<a href='https://example.com'>Visit Example</a>",
                                  'D': "<link src='https://example.com'>Visit Example</link>"},
                      'correct_answer': 'C',
                      'explanation': 'The anchor element uses href to specify the destination and '
                                     'its content to provide the clickable link text.',
                      'difficulty': 'intermediate',
                      'follow_up_question': 'Which part of the anchor element specifies the '
                                            'destination URL?',
                      'follow_up_answer': 'C',
                      'hint': 'In a valid anchor, identify the attribute that holds the URL rather '
                              'than the clickable words.',
                      'follow_up_options': {'A': 'The text between the tags',
                                            'B': 'The opening <a> tag name',
                                            'C': 'The href attribute',
                                            'D': 'The closing </a> tag'}}],
 'html-lists-forms': [{'question_text': 'Which HTML element creates an unordered list?',
                       'options': {'A': '<ol>', 'B': '<ul>', 'C': '<li>', 'D': '<list>'},
                       'correct_answer': 'B',
                       'explanation': 'The <ul> element creates an unordered list, normally '
                                      'displayed with bullet points.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'Which HTML element creates an individual item inside '
                                             'an unordered list?',
                       'follow_up_answer': 'B',
                       'hint': 'An unordered list is commonly shown with bullets rather than '
                               'numbers.',
                       'follow_up_options': {'A': '<ol>', 'B': '<ul>', 'C': '<li>', 'D': '<list>'}},
                      {'question_text': 'Which HTML element creates an ordered list?',
                       'options': {'A': '<ul>', 'B': '<li>', 'C': '<ol>', 'D': '<dl>'},
                       'correct_answer': 'C',
                       'explanation': 'The <ol> element creates an ordered list, normally '
                                      'displayed with numbers.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'When would you use an ordered list instead of an '
                                             'unordered list?',
                       'follow_up_answer': 'C',
                       'hint': 'Use an ordered list when the sequence or ranking of items matters.',
                       'follow_up_options': {'A': '<ul>', 'B': '<li>', 'C': '<ol>', 'D': '<dl>'}},
                      {'question_text': 'Which element defines an individual item in an HTML list?',
                       'options': {'A': '<li>', 'B': '<item>', 'C': '<ul>', 'D': '<list-item>'},
                       'correct_answer': 'A',
                       'explanation': 'The <li> element defines a list item inside an ordered or '
                                      'unordered list.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'Can an <li> element be used inside both <ol> and '
                                             '<ul>?',
                       'follow_up_answer': 'A',
                       'hint': 'The list container can be ordered or unordered; each individual '
                               'entry uses the same item element.',
                       'follow_up_options': {'A': '<li>',
                                             'B': '<item>',
                                             'C': '<ul>',
                                             'D': '<list-item>'}},
                      {'question_text': 'Which HTML code correctly creates an ordered list '
                                        'containing two items?',
                       'options': {'A': '<ul><li>HTML</li><li>CSS</li></ul>',
                                   'B': '<ol><item>HTML</item><item>CSS</item></ol>',
                                   'C': '<ol><li>HTML</li><li>CSS</li></ol>',
                                   'D': '<list><ol>HTML CSS</ol></list>'},
                       'correct_answer': 'C',
                       'explanation': 'An ordered list uses <ol>, and each individual item is '
                                      'defined using <li>.',
                       'difficulty': 'intermediate',
                       'follow_up_question': 'Which element should contain the individual list '
                                             'items in this example?',
                       'follow_up_answer': 'C',
                       'hint': 'The outer ordered-list element wraps each list item.',
                       'follow_up_options': {'A': '<ul> containing <li> elements',
                                             'B': '<ol> containing <item> elements',
                                             'C': '<ol> containing <li> elements',
                                             'D': '<list> containing text only'}},
                      {'question_text': 'Which HTML element is used to create a form?',
                       'options': {'A': '<input>',
                                   'B': '<form>',
                                   'C': '<fieldset>',
                                   'D': '<label>'},
                       'correct_answer': 'B',
                       'explanation': 'The <form> element defines a form used to collect and '
                                      'submit user input.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'What is the main purpose of an HTML form?',
                       'follow_up_answer': 'B',
                       'hint': 'A form groups controls that collect information from the user.',
                       'follow_up_options': {'A': '<input>',
                                             'B': '<form>',
                                             'C': '<fieldset>',
                                             'D': '<label>'}},
                      {'question_text': 'Which input type is used to collect an email address?',
                       'options': {'A': "type='text'",
                                   'B': "type='password'",
                                   'C': "type='email'",
                                   'D': "type='url'"},
                       'correct_answer': 'C',
                       'explanation': 'The email input type provides an input field intended for '
                                      'email addresses and supports browser validation.',
                       'difficulty': 'beginner',
                       'follow_up_question': "Which input type would you choose for a user's email "
                                             'address?',
                       'follow_up_answer': 'C',
                       'hint': 'HTML provides a specific input type intended for email addresses.',
                       'follow_up_options': {'A': "type='text'",
                                             'B': "type='password'",
                                             'C': "type='email'",
                                             'D': "type='url'"}},
                      {'question_text': 'What is the purpose of the required attribute?',
                       'options': {'A': 'It makes an input field mandatory before form submission',
                                   'B': 'It hides an input field',
                                   'C': 'It automatically submits the form',
                                   'D': 'It changes the input into a button'},
                       'correct_answer': 'A',
                       'explanation': 'The required attribute indicates that a value must be '
                                      'provided before the form can be submitted.',
                       'difficulty': 'intermediate',
                       'follow_up_question': 'What happens if a required input is left empty '
                                             'during normal browser form validation?',
                       'follow_up_answer': 'A',
                       'hint': 'The required attribute makes a field mandatory during normal '
                               'browser validation.',
                       'follow_up_options': {'A': 'The browser blocks submission until a value is '
                                                  'supplied',
                                             'B': 'The field is hidden',
                                             'C': 'The form submits automatically',
                                             'D': 'The input becomes a button'}},
                      {'question_text': 'Which attribute connects a label to an input element?',
                       'options': {'A': 'name', 'B': 'class', 'C': 'target', 'D': 'for'},
                       'correct_answer': 'D',
                       'explanation': "The label's for attribute should match the input element's "
                                      'id.',
                       'difficulty': 'intermediate',
                       'follow_up_question': "If an input has id='email', what should the "
                                             "corresponding label's for attribute be?",
                       'follow_up_answer': 'D',
                       'hint': "The label's for value must match the input's id.",
                       'follow_up_options': {'A': "name='email'",
                                             'B': "class='email'",
                                             'C': "target='email'",
                                             'D': "for='email'"}},
                      {'question_text': 'Which input type hides the characters entered by a user?',
                       'options': {'A': "type='text'",
                                   'B': "type='password'",
                                   'C': "type='hidden'",
                                   'D': "type='number'"},
                       'correct_answer': 'B',
                       'explanation': 'The password input type masks the characters displayed '
                                      'while the user enters a password. It does not itself '
                                      'encrypt or securely transmit the password.',
                       'difficulty': 'beginner',
                       'follow_up_question': "Does type='password' automatically encrypt a "
                                             'password before sending it to a server?',
                       'follow_up_answer': 'B',
                       'hint': 'The password input masks the characters visually, but that is not '
                               'encryption.',
                       'follow_up_options': {'A': 'Yes, it encrypts the password automatically',
                                             'B': 'No, it only masks the displayed characters',
                                             'C': 'It sends the password to a database',
                                             'D': 'It changes the password into a hidden input'}},
                      {'question_text': 'Which form attribute specifies the URL where submitted '
                                        'form data is sent?',
                       'options': {'A': 'method', 'B': 'target', 'C': 'action', 'D': 'name'},
                       'correct_answer': 'C',
                       'explanation': 'The action attribute specifies the destination URL that '
                                      'processes the submitted form data.',
                       'difficulty': 'intermediate',
                       'follow_up_question': 'Which form attribute specifies whether data is '
                                             'submitted using GET or POST?',
                       'follow_up_answer': 'C',
                       'hint': 'The action attribute names the destination; another attribute '
                               'chooses GET or POST.',
                       'follow_up_options': {'A': 'method',
                                             'B': 'target',
                                             'C': 'action',
                                             'D': 'name'}}],
 'css-fundamentals': [{'question_text': 'What does CSS stand for?',
                       'options': {'A': 'Computer Style Sheets',
                                   'B': 'Cascading Style Sheets',
                                   'C': 'Creative Styling System',
                                   'D': 'Colorful Style Syntax'},
                       'correct_answer': 'B',
                       'explanation': 'CSS stands for Cascading Style Sheets. It controls the '
                                      'presentation and layout of HTML documents.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'What is the main purpose of CSS in web development?',
                       'follow_up_answer': 'B',
                       'hint': 'CSS is the language used to describe how HTML content should look.',
                       'follow_up_options': {'A': 'Computer Style Sheets',
                                             'B': 'Cascading Style Sheets',
                                             'C': 'Creative Styling System',
                                             'D': 'Colorful Style Syntax'}},
                      {'question_text': 'Which symbol is used to select an HTML class in CSS?',
                       'options': {'A': '#', 'B': '@', 'C': '.', 'D': '*'},
                       'correct_answer': 'C',
                       'explanation': 'A dot (.) is used to select elements by class name in CSS.',
                       'difficulty': 'beginner',
                       'follow_up_question': "If an HTML element has class='box', how do you "
                                             'select it in CSS?',
                       'follow_up_answer': 'C',
                       'hint': 'A class selector starts with a punctuation mark that looks like a '
                               'dot.',
                       'follow_up_options': {'A': '#', 'B': '@', 'C': '.', 'D': '*'}},
                      {'question_text': 'Which symbol is used to select an HTML element by its ID?',
                       'options': {'A': '#', 'B': '.', 'C': '&', 'D': '$'},
                       'correct_answer': 'A',
                       'explanation': 'The hash symbol (#) is used to select an element by its ID.',
                       'difficulty': 'beginner',
                       'follow_up_question': "If an element has id='header', what CSS selector "
                                             'targets it?',
                       'follow_up_answer': 'A',
                       'hint': 'An ID selector starts with the hash symbol.',
                       'follow_up_options': {'A': '#', 'B': '.', 'C': '&', 'D': '$'}},
                      {'question_text': 'Which CSS selector targets all paragraph elements?',
                       'options': {'A': '.p', 'B': '#p', 'C': '*p', 'D': 'p'},
                       'correct_answer': 'D',
                       'explanation': 'An element selector uses the HTML tag name directly, such '
                                      'as p for all paragraph elements.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'What does the selector h1 target?',
                       'follow_up_answer': 'D',
                       'hint': 'To select every paragraph element, use its tag name directly.',
                       'follow_up_options': {'A': '.p', 'B': '#p', 'C': '*p', 'D': 'p'}},
                      {'question_text': "In the CSS rule 'p { color: red; }', what is 'color'?",
                       'options': {'A': 'A selector',
                                   'B': 'A property',
                                   'C': 'A value',
                                   'D': 'An HTML element'},
                       'correct_answer': 'B',
                       'explanation': 'Color is the CSS property, while red is its value.',
                       'difficulty': 'beginner',
                       'follow_up_question': "In 'color: red;', what is the value?",
                       'follow_up_answer': 'B',
                       'hint': 'In a declaration, the property is the name before the colon.',
                       'follow_up_options': {'A': 'A selector',
                                             'B': 'A property',
                                             'C': 'A value',
                                             'D': 'An HTML element'}},
                      {'question_text': 'Which HTML attribute connects an element to a CSS class?',
                       'options': {'A': 'style', 'B': 'id', 'C': 'class', 'D': 'css'},
                       'correct_answer': 'C',
                       'explanation': 'The class attribute assigns one or more class names to an '
                                      'HTML element.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'Can multiple HTML elements use the same class name?',
                       'follow_up_answer': 'C',
                       'hint': 'The HTML class attribute assigns a reusable class name to '
                               'elements.',
                       'follow_up_options': {'A': 'style', 'B': 'id', 'C': 'class', 'D': 'css'}},
                      {'question_text': 'Which method of adding CSS uses a separate .css file?',
                       'options': {'A': 'External CSS',
                                   'B': 'Inline CSS',
                                   'C': 'Internal CSS',
                                   'D': 'Embedded JavaScript'},
                       'correct_answer': 'A',
                       'explanation': 'External CSS stores styling rules in a separate stylesheet '
                                      'that can be linked to HTML documents.',
                       'difficulty': 'beginner',
                       'follow_up_question': 'Which HTML element is commonly used to connect an '
                                             'external stylesheet?',
                       'follow_up_answer': 'A',
                       'hint': 'A separate stylesheet file linked from HTML is an example of '
                               'external CSS.',
                       'follow_up_options': {'A': 'External CSS',
                                             'B': 'Inline CSS',
                                             'C': 'Internal CSS',
                                             'D': 'Embedded JavaScript'}},
                      {'question_text': 'Which HTML element is used to write internal CSS?',
                       'options': {'A': '<css>', 'B': '<script>', 'C': '<style>', 'D': '<design>'},
                       'correct_answer': 'C',
                       'explanation': 'The style element contains internal CSS rules, normally '
                                      'inside the document head.',
                       'difficulty': 'intermediate',
                       'follow_up_question': 'Where is the style element normally placed?',
                       'follow_up_answer': 'C',
                       'hint': 'Internal CSS rules are written inside the style element.',
                       'follow_up_options': {'A': '<css>',
                                             'B': '<script>',
                                             'C': '<style>',
                                             'D': '<design>'}},
                      {'question_text': 'Which HTML attribute is used to write inline CSS?',
                       'options': {'A': 'class', 'B': 'style', 'C': 'href', 'D': 'design'},
                       'correct_answer': 'B',
                       'explanation': 'The style attribute allows CSS declarations to be written '
                                      'directly on an HTML element.',
                       'difficulty': 'intermediate',
                       'follow_up_question': 'Write an example of inline CSS that makes text red.',
                       'follow_up_answer': 'B',
                       'hint': 'Inline CSS is written directly on an HTML element using a '
                               'particular attribute.',
                       'follow_up_options': {'A': 'class',
                                             'B': 'style',
                                             'C': 'href',
                                             'D': 'design'}},
                      {'question_text': 'Which HTML code correctly links an external CSS file '
                                        'named style.css?',
                       'options': {'A': "<css href='style.css'>",
                                   'B': "<script src='style.css'></script>",
                                   'C': "<style src='style.css'>",
                                   'D': "<link rel='stylesheet' href='style.css'>"},
                       'correct_answer': 'D',
                       'explanation': "The link element with rel='stylesheet' and an href "
                                      'attribute connects an external CSS file.',
                       'difficulty': 'intermediate',
                       'follow_up_question': 'What does href specify in the link element?',
                       'follow_up_answer': 'D',
                       'hint': 'An external stylesheet is connected using a link element with rel '
                               'set to stylesheet.',
                       'follow_up_options': {'A': "<css href='style.css'>",
                                             'B': "<script src='style.css'></script>",
                                             'C': "<style src='style.css'>",
                                             'D': "<link rel='stylesheet' href='style.css'>"}}],
 'css-styling-box-model': [{'question_text': 'Which CSS property changes the text color?',
                            'options': {'A': 'background-color',
                                        'B': 'font-style',
                                        'C': 'color',
                                        'D': 'text-color'},
                            'correct_answer': 'C',
                            'explanation': 'The color property sets the foreground color of an '
                                           "element's text.",
                            'difficulty': 'beginner',
                            'follow_up_question': 'Which CSS declaration would make paragraph text '
                                                  'blue?',
                            'follow_up_answer': 'C',
                            'hint': 'The foreground text color is controlled by the property named '
                                    'color.',
                            'follow_up_options': {'A': 'background-color',
                                                  'B': 'font-style',
                                                  'C': 'color',
                                                  'D': 'text-color'}},
                           {'question_text': 'Which CSS property changes the background color of '
                                             'an element?',
                            'options': {'A': 'background-color',
                                        'B': 'color',
                                        'C': 'font-color',
                                        'D': 'background-style'},
                            'correct_answer': 'A',
                            'explanation': 'The background-color property sets the background '
                                           'color of an element.',
                            'difficulty': 'beginner',
                            'follow_up_question': 'Write a CSS declaration that gives an element a '
                                                  'yellow background.',
                            'follow_up_answer': 'A',
                            'hint': "The property's name describes the color behind an element's "
                                    'content.',
                            'follow_up_options': {'A': 'background-color',
                                                  'B': 'color',
                                                  'C': 'font-color',
                                                  'D': 'background-style'}},
                           {'question_text': 'Which CSS property controls the size of text?',
                            'options': {'A': 'text-weight',
                                        'B': 'font-size',
                                        'C': 'font-family',
                                        'D': 'text-align'},
                            'correct_answer': 'B',
                            'explanation': 'The font-size property controls the size of text.',
                            'difficulty': 'beginner',
                            'follow_up_question': 'Which property would you use to make a heading '
                                                  '24 pixels in size?',
                            'follow_up_answer': 'B',
                            'hint': 'The property name combines font and size.',
                            'follow_up_options': {'A': 'text-weight',
                                                  'B': 'font-size',
                                                  'C': 'font-family',
                                                  'D': 'text-align'}},
                           {'question_text': 'Which CSS property specifies the typeface used for '
                                             'text?',
                            'options': {'A': 'font-size',
                                        'B': 'font-weight',
                                        'C': 'text-style',
                                        'D': 'font-family'},
                            'correct_answer': 'D',
                            'explanation': 'The font-family property specifies the typeface or '
                                           'font stack used to display text.',
                            'difficulty': 'beginner',
                            'follow_up_question': 'Write a CSS declaration that uses Arial as the '
                                                  'preferred font.',
                            'follow_up_answer': 'D',
                            'hint': 'A font stack is specified with the property that names the '
                                    'font family.',
                            'follow_up_options': {'A': 'font-size',
                                                  'B': 'font-weight',
                                                  'C': 'text-style',
                                                  'D': 'font-family'}},
                           {'question_text': 'Which CSS property controls the thickness or '
                                             'boldness of text?',
                            'options': {'A': 'font-weight',
                                        'B': 'font-size',
                                        'C': 'text-align',
                                        'D': 'font-family'},
                            'correct_answer': 'A',
                            'explanation': 'The font-weight property controls the weight of '
                                           'characters, such as normal or bold.',
                            'difficulty': 'beginner',
                            'follow_up_question': 'Which CSS declaration makes text bold?',
                            'follow_up_answer': 'A',
                            'hint': 'The property that controls normal, bold and numeric text '
                                    'thickness is font-weight.',
                            'follow_up_options': {'A': 'font-weight',
                                                  'B': 'font-size',
                                                  'C': 'text-align',
                                                  'D': 'font-family'}},
                           {'question_text': 'What does padding control in the CSS box model?',
                            'options': {'A': 'Space outside the border',
                                        'B': 'The border thickness',
                                        'C': 'Space between the content and the border',
                                        'D': 'The space between separate HTML documents'},
                            'correct_answer': 'C',
                            'explanation': "Padding creates space between an element's content and "
                                           'its border.',
                            'difficulty': 'intermediate',
                            'follow_up_question': 'If you want more space inside a box, between '
                                                  'its text and border, which property would you '
                                                  'change?',
                            'follow_up_answer': 'C',
                            'hint': 'Padding is the inner spacing between content and its border.',
                            'follow_up_options': {'A': 'Space outside the border',
                                                  'B': 'Border thickness',
                                                  'C': 'Space between content and border',
                                                  'D': 'Space between documents'}},
                           {'question_text': 'What does margin control?',
                            'options': {'A': 'Space inside the content',
                                        'B': "Space outside an element's border",
                                        'C': 'Text size',
                                        'D': 'Border color'},
                            'correct_answer': 'B',
                            'explanation': "Margin creates space outside an element's border, "
                                           'separating it from neighboring elements.',
                            'difficulty': 'intermediate',
                            'follow_up_question': 'Which property would you use to create 20 '
                                                  'pixels of space outside an element?',
                            'follow_up_answer': 'B',
                            'hint': 'Margin creates spacing outside the border, separating '
                                    'neighboring elements.',
                            'follow_up_options': {'A': 'Space inside content',
                                                  'B': 'Space outside the border',
                                                  'C': 'Text size',
                                                  'D': 'Border color'}},
                           {'question_text': 'Which CSS property is used to add a visible border '
                                             'around an element?',
                            'options': {'A': 'outline-color',
                                        'B': 'margin',
                                        'C': 'padding',
                                        'D': 'border'},
                            'correct_answer': 'D',
                            'explanation': "The border property defines an element's border, "
                                           'including its width, style and color.',
                            'difficulty': 'beginner',
                            'follow_up_question': 'Write a CSS declaration for a 1-pixel solid '
                                                  'black border.',
                            'follow_up_answer': 'D',
                            'hint': 'The shorthand property for border width, style and color is '
                                    'border.',
                            'follow_up_options': {'A': 'outline-color',
                                                  'B': 'margin',
                                                  'C': 'padding',
                                                  'D': 'border'}},
                           {'question_text': 'Which four components make up the traditional CSS '
                                             'box model?',
                            'options': {'A': 'Content, padding, border and margin',
                                        'B': 'Width, height, color and font',
                                        'C': 'Text, image, background and shadow',
                                        'D': 'Header, body, footer and section'},
                            'correct_answer': 'A',
                            'explanation': 'The CSS box model consists of content, padding, border '
                                           'and margin.',
                            'difficulty': 'intermediate',
                            'follow_up_question': 'Which box model component is located '
                                                  'immediately outside the content?',
                            'follow_up_answer': 'A',
                            'hint': 'Read the box model from the inside outward: content, padding, '
                                    'border, then margin.',
                            'follow_up_options': {'A': 'Content, padding, border and margin',
                                                  'B': 'Width, height, color and font',
                                                  'C': 'Text, image, background and shadow',
                                                  'D': 'Header, body, footer and section'}},
                           {'question_text': 'What does box-sizing: border-box do?',
                            'options': {'A': "Removes the element's border",
                                        'B': 'Makes all elements square',
                                        'C': 'Includes padding and border within the declared '
                                             'width and height',
                                        'D': 'Adds margin automatically'},
                            'correct_answer': 'C',
                            'explanation': 'With border-box, the declared width and height include '
                                           'the content, padding and border. Margin remains '
                                           'outside.',
                            'difficulty': 'intermediate',
                            'follow_up_question': 'If an element has width: 200px and box-sizing: '
                                                  'border-box, is its padding included in that '
                                                  '200px width?',
                            'follow_up_answer': 'C',
                            'hint': 'With border-box, padding and border are included in the '
                                    'declared width and height.',
                            'follow_up_options': {'A': 'It removes the border',
                                                  'B': 'It makes all elements square',
                                                  'C': 'It includes padding and border in the '
                                                       'declared dimensions',
                                                  'D': 'It adds margin automatically'}}],
 'css-layout-positioning': [{'question_text': 'Which CSS display value makes an element start on a '
                                              'new line and normally take up the available width?',
                             'options': {'A': 'inline',
                                         'B': 'block',
                                         'C': 'none',
                                         'D': 'inline-block'},
                             'correct_answer': 'B',
                             'explanation': 'A block-level element normally starts on a new line '
                                            'and occupies the available width of its container.',
                             'difficulty': 'easy',
                             'follow_up_question': 'What is one common example of a block-level '
                                                   'HTML element?',
                             'follow_up_answer': 'B',
                             'hint': 'Block elements normally begin on a new line; div is a common '
                                     'example.',
                             'follow_up_options': {'A': 'inline',
                                                   'B': 'block',
                                                   'C': 'none',
                                                   'D': 'inline-block'}},
                            {'question_text': 'What is the main characteristic of display: inline?',
                             'options': {'A': 'The element always starts on a new line',
                                         'B': 'The element is removed from the page',
                                         'C': 'The element flows within the current line of text',
                                         'D': 'The element takes up the full width'},
                             'correct_answer': 'C',
                             'explanation': 'Inline elements flow alongside surrounding text and '
                                            'do not normally start on a new line.',
                             'difficulty': 'easy',
                             'follow_up_question': 'Name one common inline HTML element.',
                             'follow_up_answer': 'C',
                             'hint': 'Inline elements flow within a line alongside surrounding '
                                     'text.',
                             'follow_up_options': {'A': 'Starts on a new line',
                                                   'B': 'Is removed from the page',
                                                   'C': 'Flows within the current line',
                                                   'D': 'Takes the full width'}},
                            {'question_text': 'Which display value allows an element to flow '
                                              'inline while also accepting width and height?',
                             'options': {'A': 'block',
                                         'B': 'none',
                                         'C': 'inline',
                                         'D': 'inline-block'},
                             'correct_answer': 'D',
                             'explanation': 'Inline-block elements flow alongside other inline '
                                            'content but can have their width and height '
                                            'explicitly set.',
                             'difficulty': 'medium',
                             'follow_up_question': 'If an element has display: inline-block, can '
                                                   'you set its width?',
                             'follow_up_answer': 'D',
                             'hint': 'Inline-block elements can sit inline while still accepting '
                                     'explicit width and height.',
                             'follow_up_options': {'A': 'block',
                                                   'B': 'none',
                                                   'C': 'inline',
                                                   'D': 'inline-block'}},
                            {'question_text': 'Which CSS property makes an element a flex '
                                              'container?',
                             'options': {'A': 'position: flex',
                                         'B': 'display: flex',
                                         'C': 'flex-direction: block',
                                         'D': 'align-items: flex'},
                             'correct_answer': 'B',
                             'explanation': 'Setting display: flex establishes a flex formatting '
                                            "context for the element's direct children.",
                             'difficulty': 'easy',
                             'follow_up_question': 'What are the direct children of a flex '
                                                   'container called?',
                             'follow_up_answer': 'B',
                             'hint': 'A flex container is created by setting its display property '
                                     'to flex.',
                             'follow_up_options': {'A': 'position: flex',
                                                   'B': 'display: flex',
                                                   'C': 'flex-direction: block',
                                                   'D': 'align-items: flex'}},
                            {'question_text': 'Which Flexbox property aligns items along the main '
                                              'axis?',
                             'options': {'A': 'align-items',
                                         'B': 'flex-wrap',
                                         'C': 'justify-content',
                                         'D': 'align-content'},
                             'correct_answer': 'C',
                             'explanation': 'justify-content controls how flex items are '
                                            'distributed along the main axis.',
                             'difficulty': 'medium',
                             'follow_up_question': 'If flex-direction is row, which direction is '
                                                   'the main axis?',
                             'follow_up_answer': 'C',
                             'hint': 'With the default row direction, the main axis runs '
                                     'horizontally.',
                             'follow_up_options': {'A': 'align-items',
                                                   'B': 'flex-wrap',
                                                   'C': 'justify-content',
                                                   'D': 'align-content'}},
                            {'question_text': 'Which Flexbox property aligns items along the cross '
                                              'axis?',
                             'options': {'A': 'align-items',
                                         'B': 'justify-content',
                                         'C': 'flex-direction',
                                         'D': 'gap'},
                             'correct_answer': 'A',
                             'explanation': 'align-items controls the alignment of flex items '
                                            'along the cross axis.',
                             'difficulty': 'medium',
                             'follow_up_question': 'If flex-direction is row, which direction is '
                                                   'the cross axis?',
                             'follow_up_answer': 'A',
                             'hint': 'For a row flex container, the cross axis is vertical.',
                             'follow_up_options': {'A': 'align-items',
                                                   'B': 'justify-content',
                                                   'C': 'flex-direction',
                                                   'D': 'gap'}},
                            {'question_text': 'What happens when you set flex-direction: column?',
                             'options': {'A': 'Items are arranged horizontally',
                                         'B': 'Items are hidden',
                                         'C': 'Items are arranged vertically',
                                         'D': 'Items become absolutely positioned'},
                             'correct_answer': 'C',
                             'explanation': 'flex-direction: column arranges flex items '
                                            'vertically, making the main axis vertical.',
                             'difficulty': 'easy',
                             'follow_up_question': 'Which flex-direction value arranges items '
                                                   'horizontally by default?',
                             'follow_up_answer': 'C',
                             'hint': 'Column direction makes the main axis vertical and stacks '
                                     'items vertically.',
                             'follow_up_options': {'A': 'Items are arranged horizontally',
                                                   'B': 'Items are hidden',
                                                   'C': 'Items are arranged vertically',
                                                   'D': 'Items become absolutely positioned'}},
                            {'question_text': 'What is the purpose of the CSS gap property in '
                                              'Flexbox?',
                             'options': {'A': 'To hide flex items',
                                         'B': 'To add space between flex items',
                                         'C': 'To change the position of the container',
                                         'D': 'To make items overlap'},
                             'correct_answer': 'B',
                             'explanation': 'The gap property defines spacing between flex items '
                                            'without requiring margins on individual items.',
                             'difficulty': 'easy',
                             'follow_up_question': 'Which CSS property could you use to create a '
                                                   '20px gap between flex items?',
                             'follow_up_answer': 'B',
                             'hint': 'The gap property controls spacing between flex items.',
                             'follow_up_options': {'A': 'To hide flex items',
                                                   'B': 'To add space between flex items',
                                                   'C': 'To change the container position',
                                                   'D': 'To make items overlap'}},
                            {'question_text': 'Which CSS position value removes an element from '
                                              'the normal document flow and positions it relative '
                                              'to its nearest positioned ancestor in the usual '
                                              'case?',
                             'options': {'A': 'static',
                                         'B': 'relative',
                                         'C': 'absolute',
                                         'D': 'sticky'},
                             'correct_answer': 'C',
                             'explanation': 'An absolutely positioned element is removed from '
                                            'normal flow and is usually positioned relative to its '
                                            'nearest ancestor that establishes a containing block.',
                             'difficulty': 'medium',
                             'follow_up_question': 'Which CSS property can you set on a parent to '
                                                   'commonly make it the reference for an '
                                                   'absolutely positioned child?',
                             'follow_up_answer': 'B',
                             'hint': 'An absolutely positioned child commonly uses a parent with '
                                     'position: relative as its containing block.',
                             'follow_up_options': {'A': 'static',
                                                   'B': 'relative',
                                                   'C': 'absolute',
                                                   'D': 'sticky'}},
                            {'question_text': 'Which statement correctly describes position: '
                                              'fixed?',
                             'options': {'A': 'The element always stays in its original document '
                                              'position',
                                         'B': 'The element is normally positioned relative to the '
                                              'viewport',
                                         'C': 'The element moves with normal document flow',
                                         'D': 'The element is always positioned relative to its '
                                              'parent'},
                             'correct_answer': 'B',
                             'explanation': 'A fixed element is normally positioned relative to '
                                            'the viewport and stays in place while the page '
                                            'scrolls.',
                             'difficulty': 'medium',
                             'follow_up_question': 'Which position value is commonly used for a '
                                                   'navigation bar that should remain visible '
                                                   'while scrolling?',
                             'follow_up_answer': 'C',
                             'hint': 'A fixed element is normally positioned relative to the '
                                     'viewport and stays in place during scrolling.',
                             'follow_up_options': {'A': 'static',
                                                   'B': 'relative',
                                                   'C': 'fixed',
                                                   'D': 'sticky'}}]}

def seed_questions():
    initialize_database()
    db = SessionLocal()

    try:
        added = 0
        updated = 0

        for skill_slug, questions in QUESTION_BANK.items():
            skill = (
                db.query(Skill)
                .filter(Skill.slug == skill_slug)
                .first()
            )

            if not skill:
                print(f"Skill not found: {skill_slug}")
                continue

            for index, question_data in enumerate(questions, start=1):
                existing = (
                    db.query(Question)
                    .filter(
                        Question.skill_id == skill.id,
                        Question.display_order == index
                    )
                    .first()
                )

                if existing:
                    existing.question_text = question_data["question_text"]
                    existing.options = question_data["options"]
                    existing.correct_answer = question_data["correct_answer"]
                    existing.explanation = question_data["explanation"]
                    existing.difficulty = question_data["difficulty"]
                    existing.follow_up_question = question_data["follow_up_question"]
                    existing.follow_up_answer = question_data["follow_up_answer"]
                    existing.hint = question_data["hint"]
                    existing.follow_up_options = question_data["follow_up_options"]
                    existing.is_active = True
                    updated += 1
                    continue

                question = Question(
                    skill_id=skill.id,
                    question_text=question_data["question_text"],
                    options=question_data["options"],
                    correct_answer=question_data["correct_answer"],
                    explanation=question_data["explanation"],
                    difficulty=question_data["difficulty"],
                    follow_up_question=question_data["follow_up_question"],
                    follow_up_answer=question_data["follow_up_answer"],
                    hint=question_data["hint"],
                    follow_up_options=question_data["follow_up_options"],
                    display_order=index,
                    is_active=True,
                )

                db.add(question)
                added += 1

        db.commit()

        print(f"\nSuccessfully added {added} questions.")
        print(f"Successfully updated {updated} existing questions.")
        print(f"Total questions in database: {db.query(Question).count()}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_questions()
