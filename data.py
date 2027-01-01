

D = "https://docs.python.org/3/tutorial/"

EXTRA_QUESTIONS = {'var': [('Which assignment stores 10 in x?', ['x == 10', 'x = 10', '10 = x', 'x :=: 10'], 1), ('What is the type of "hello"?', ['int', 'float', 'str', 'bool'], 2), ('Which converts "42" to an integer?', ['str(42)', 'int("42")', 'float("42")', 'bool("42")'], 1), ('What does type(3.5) return?', ['int', 'float', 'str', 'list'], 1), ('Which value is a Boolean?', ['"True"', '1', 'True', '"False"'], 2), ('What is the result of 7 // 2?', ['3', '3.5', '4', '1'], 0), ('Which is a valid variable name?', ['first name', 'class', 'first_name', '2nd_name'], 2), ('What does input() return by default?', ['int', 'str', 'bool', 'float'], 1)], 'cond': [('Which keyword checks another condition after if?', ['else if', 'elif', 'otherwise', 'when'], 1), ('What is the result of 5 > 3?', ['False', 'None', 'True', 'Error'], 2), ('Which operator means logical AND?', ['&&', 'and', '&and', 'all'], 1), ('Which block runs when an if condition is false and no elif matches?', ['try', 'finally', 'else', 'for'], 2), ('What does bool("") return?', ['True', 'False', 'None', 'Error'], 1), ('Which operator checks inequality?', ['<>', '!=', '=', '!=='], 1), ('What is the result of 4 == 4.0?', ['True', 'False', 'None', 'Error'], 0), ('Which keyword starts a conditional branch?', ['if', 'loop', 'check', 'caseif'], 0)], 'loop': [('Which loop is commonly used to iterate over a list?', ['if', 'for', 'try', 'class'], 1), ('What does continue do?', ['Ends the program', 'Skips to the next iteration', 'Exits the loop', 'Restarts Python'], 1), ('How many times does range(4) iterate?', ['3', '4', '5', '0'], 1), ('Which loop repeats while a condition is true?', ['while', 'switch', 'foreach', 'repeat-until'], 0), ('What does break do?', ['Skips one iteration', 'Exits the nearest loop', 'Pauses the loop', 'Defines a loop'], 1), ('What does pass do?', ['Raises an error', 'Does nothing as a placeholder', 'Ends a loop', 'Repeats a loop'], 1), ('What is the first value in range(2, 5)?', ['0', '1', '2', '5'], 2), ('Which function produces a sequence of integers?', ['items()', 'range()', 'count()', 'sequence()'], 1)], 'func': [('Which statement sends a value back from a function?', ['print', 'yieldfrom', 'return', 'break'], 2), ('What is a parameter?', ['A variable in a function definition', 'A returned error', 'A module name', 'A loop condition'], 0), ('Which call invokes greet?', ['def greet', 'greet()', 'call greet', 'run:greet'], 1), ('What is a default argument?', ['An argument with a preset value', 'A required import', 'A global variable', 'A return type'], 0), ('Which symbol is used for keyword arguments?', ['@', '=', ':', '->'], 1), ('What does *args collect?', ['Keyword arguments in a dict', 'Extra positional arguments in a tuple', 'Only integers', 'Return values'], 1), ('What does a docstring describe?', ['A function or module', 'A runtime error', 'A list index', 'A package version'], 0), ('Which scope is local to a function call?', ['Built-in', 'Global', 'Local', 'Package'], 2)], 'list': [('Which method adds one item to a list?', ['append()', 'add()', 'push_item()', 'insert_all()'], 0), ('Which list operation removes and returns the last item by default?', ['clear()', 'pop()', 'remove_all()', 'discard()'], 1), ('What is the length of [4, 5, 6]?', ['2', '3', '4', '6'], 1), ('Which syntax creates an empty list?', ['{}', '()', '[]', '<>'], 2), ('Can a Python list contain mixed data types?', ['Yes', 'No', 'Only numbers', 'Only strings'], 0), ('Which method sorts a list in place?', ['sorted_in()', 'order()', 'sort()', 'arrange()'], 2), ('What does tuple([1, 2]) create?', ['A set', 'A tuple', 'A dictionary', 'A string'], 1), ('What is the result of [10, 20, 30][1]?', ['10', '20', '30', '1'], 1)], 'dict': [('Which syntax accesses key "name"?', ['d.name', 'd["name"]', 'd(name)', 'd->name'], 1), ('Which method returns dictionary keys?', ['values()', 'items()', 'keys()', 'getkeys()'], 2), ('What does d["missing"] do if key is absent?', ['Returns None', 'Raises KeyError', 'Returns 0', 'Creates the key'], 1), ('Which method safely retrieves a value with a fallback?', ['fetch()', 'get()', 'take()', 'value()'], 1), ('What does items() provide?', ['Key-value pairs', 'Only values', 'Only keys', 'Sorted keys'], 0), ('Can dictionary values be duplicated?', ['Yes', 'No', 'Only integers', 'Only strings'], 0), ('Which literal creates an empty dictionary?', ['[]', '()', '{}', 'set()'], 2), ('Which operation updates key k to value 5?', ['d[k] = 5', 'd(k) = 5', 'd.add(k, 5)', 'd == k:5'], 0)], 'file': [('Which mode opens a file for reading?', ['w', 'r', 'a', 'x'], 1), ('Which mode opens a file for appending?', ['r', 'w', 'a', 'x'], 2), ('What does read() return?', ['File contents', 'File name', 'File permissions', 'A file object only'], 0), ('Which exception may occur when a file is absent?', ['ValueError', 'FileNotFoundError', 'NameError', 'IndexError'], 1), ('Why use try/except?', ['To handle exceptions', 'To define classes', 'To sort files', 'To import modules'], 0), ('What does write() do in write mode?', ['Reads content', 'Writes content', 'Closes Python', 'Deletes the folder'], 1), ('Which method reads one line?', ['readline()', 'readallline()', 'line()', 'getrow()'], 0), ('What is the main benefit of a with statement for files?', ['Automatic resource cleanup', 'Faster internet', 'File compression', 'Password protection'], 0)], 'oop': [('Which keyword defines a class?', ['object', 'class', 'defclass', 'struct'], 1), ('An object is an instance of a...', ['function', 'module', 'class', 'loop'], 2), ('Which concept lets a class reuse another class behavior?', ['Iteration', 'Inheritance', 'Tokenization', 'Serialization'], 1), ('What is an instance attribute?', ['Data belonging to an object', 'A Python keyword', 'A module import', 'A database row'], 0), ('Which method commonly represents an object as text?', ['__str__', '__loop__', '__text__', '__reprs__'], 0), ('What does super() help access?', ['Parent-class behavior', 'Global variables only', 'The operating system', 'List indexes'], 0), ('Which term means hiding internal implementation details?', ['Encapsulation', 'Compilation', 'Iteration', 'Filtering'], 0), ('Can a class define multiple methods?', ['Yes', 'No', 'Only one', 'Only two'], 0)], 'web': [('Which object commonly creates a Flask application?', ['Flask(__name__)', 'app.start()', 'Server()', 'Web.create()'], 0), ('Which decorator maps a URL to a view function?', ['@app.url', '@app.route', '@route.map', '@flask.geturl'], 1), ('Which function commonly returns JSON in Flask?', ['jsonify()', 'json()', 'to_json_file()', 'make_dict()'], 0), ('Which request attribute contains submitted form data?', ['request.form', 'request.page', 'request.bodyform', 'request.input'], 0), ('Which HTTP method is generally used to retrieve a resource?', ['POST', 'GET', 'PATCH', 'DELETE'], 1), ('What does a Flask view function return?', ['A response', 'Only a class', 'A database schema', 'A Python package'], 0), ('Which method can define accepted HTTP methods on a route?', ['methods=["GET", "POST"]', 'verbs="all"', 'http=True', 'allow_methods()'], 0), ('What is a template commonly rendered with?', ['render_template()', 'show_html()', 'open_template()', 'flask_page()'], 0)], 'ml': [('What is a feature in machine learning?', ['An input variable', 'The final prediction only', 'A model error', 'A file extension'], 0), ('What is a label in supervised learning?', ['The target value', 'A missing row', 'A model parameter file', 'A chart title'], 0), ('Which task predicts a continuous number?', ['Classification', 'Regression', 'Clustering', 'Tokenization'], 1), ('Which method learns from labeled examples?', ['Supervised learning', 'Unsupervised learning', 'Random sampling', 'Rendering'], 0), ('Why split data into train and test sets?', ['To assess generalization', 'To increase column names', 'To remove all features', 'To encode labels only'], 0), ('What is overfitting?', ['Model learns training data too closely', 'Model has no parameters', 'Dataset has no rows', 'Model only predicts averages'], 0), ('Which metric is often used for classification?', ['Accuracy', 'Mean file size', 'Pixel width', 'SQL count'], 0), ('What does a model do after training?', ['Makes predictions on new inputs', 'Automatically labels every dataset perfectly', 'Deletes training data', 'Creates HTML pages'], 0)], 'mlprep': [('Why remove duplicate records?', ['To reduce repeated observations', 'To increase missing values', 'To change target labels', 'To create more columns'], 0), ('Which technique converts categories into numeric indicators?', ['One-hot encoding', 'Normalization only', 'Token deletion', 'Sampling'], 0), ('What is a common way to handle missing numeric values?', ['Use the median', 'Rename the column', 'Convert all rows to text', 'Delete the target definition'], 0), ('Why scale numerical features?', ['Put features on comparable scales', 'Sort rows alphabetically', 'Remove labels', 'Increase image resolution'], 0), ('What is data leakage?', ['Using information unavailable at prediction time', 'Compressing a dataset', 'Saving a CSV', 'Removing duplicates'], 0), ('When should preprocessing parameters be fit?', ['On training data only', 'On test data only', 'On future production labels', 'Separately on each prediction'], 0), ('Which tool is commonly used for tabular data in Python?', ['pandas', 'turtle', ' tkinter', 'pygame'], 0), ('What does train-test split separate?', ['Training and evaluation subsets', 'Rows and column names', 'Images and audio', 'Labels and file paths'], 0)], 'dl': [('What is a neuron in an artificial neural network?', ['A computational unit', 'A database table', 'A file format', 'A CSS selector'], 0), ('What do weights represent?', ['Learnable connection parameters', 'Dataset filenames', 'Class labels only', 'Network addresses'], 0), ('What is an epoch?', ['One pass through the training dataset', 'One input feature', 'A type of activation', 'A validation metric'], 0), ('What does backpropagation calculate?', ['Gradients for updating parameters', 'Image dimensions', 'Database keys', 'Text tokens'], 0), ('Why use an activation function?', ['Introduce non-linearity', 'Store model files', 'Sort training rows', 'Remove all weights'], 0), ('Which function is often used for multi-class output?', ['Softmax', 'ReLU only', 'SQL COUNT', 'Hash'], 0), ('What is a batch?', ['A group of training examples processed together', 'A model architecture name', 'A single class label', 'A saved checkpoint folder'], 0), ('What can dropout help reduce?', ['Overfitting', 'Input resolution', 'Number of classes', 'Dataset licensing'], 0)], 'nlp': [('What is a corpus?', ['A collection of text documents', 'A neural network layer', 'An image folder', 'A database key'], 0), ('What is stemming?', ['Reducing words to a root-like form', 'Translating every word', 'Counting images', 'Removing punctuation only'], 0), ('What is a stop word?', ['A frequent word often filtered in some tasks', 'A model prediction', 'A sentence boundary only', 'A training label'], 0), ('What does sentiment analysis identify?', ['Opinion or emotional tone in text', 'Image objects', 'Database duplicates', 'Audio sample rate'], 0), ('What is an n-gram?', ['A sequence of n tokens', 'A neural network optimizer', 'A file encoding', 'A class label'], 0), ('What is an embedding?', ['A numeric vector representing text or tokens', 'A sorted word list only', 'A CSV delimiter', 'A test case'], 0), ('Which task assigns text to predefined categories?', ['Text classification', 'Image segmentation', 'Regression testing', 'Database normalization'], 0), ('Why is text normalization used?', ['To make text forms more consistent', 'To increase sentence length', 'To add random tokens', 'To convert text into images'], 0)], 'cv': [('What is image classification?', ['Assigning a label to an image', 'Finding every object coordinate', 'Removing image metadata', 'Sorting image filenames'], 0), ('What does image segmentation produce?', ['A label for each pixel or region', 'One filename only', 'A database index', 'A text summary'], 0), ('What is a bounding box?', ['A rectangle locating an object', 'A color palette', 'An image compression type', 'A training epoch'], 0), ('What does object detection combine?', ['Class labels and object locations', 'Only image captions', 'Audio and text', 'Database joins'], 0), ('What is a pixel?', ['A smallest addressable image element', 'A model layer', 'A file directory', 'A class name'], 0), ('Why split image data into train and validation sets?', ['To evaluate model performance during development', 'To increase image size', 'To remove labels', 'To convert RGB to text'], 0), ('What does augmentation do?', ['Creates varied training examples from existing data', 'Deletes all training images', 'Changes model labels randomly at test time', 'Stores images in SQL'], 0), ('What does RGB represent?', ['Red, green, and blue color channels', 'Rows, grids, and borders', 'A model optimizer', 'Three image classes'], 0)], 'sqlbasic': [('Which command creates a database table?', ['CREATE TABLE', 'MAKE TABLE', 'NEW TABLE', 'INSERT TABLE'], 0), ('Which command changes existing row values?', ['UPDATE', 'SELECT', 'CREATE', 'GRANT'], 0), ('Which command removes selected rows?', ['DELETE', 'DROP DATABASE', 'ALTER', 'SHOW'], 0), ('Which clause identifies the table to query?', ['FROM', 'INTO', 'VALUES', 'SET'], 0), ('Which keyword avoids duplicate result rows?', ['DISTINCT', 'UNIQUE ROWS', 'SINGLE', 'ONLY'], 0), ('Which statement adds a new table row?', ['INSERT INTO', 'UPDATE TABLE', 'ALTER ROW', 'SELECT INTO'], 0), ('What does a database table contain?', ['Rows and columns', 'Only files', 'Only queries', 'Web pages'], 0), ('Which command removes a table definition?', ['DROP TABLE', 'DELETE ROW', 'CLEAR TABLE', 'REMOVE COLUMN'], 0)], 'sqlwhere': [('Which operator checks a range of values?', ['BETWEEN', 'JOIN', 'ORDER', 'GROUP'], 0), ('Which operator matches a pattern?', ['LIKE', 'INTO', 'AS', 'ALL'], 0), ('Which wildcard represents any sequence in LIKE?', ['%', '_', '*', '?'], 0), ('Which clause limits grouped results by an aggregate condition?', ['HAVING', 'WHERE only', 'ORDER BY', 'FROM'], 0), ('How do you sort from highest to lowest?', ['ORDER BY score DESC', 'ORDER BY score ASC', 'SORT score HIGH', 'WHERE score DESC'], 0), ('Which operator checks membership in a list?', ['IN', 'IS', 'ON', 'AS'], 0), ('How do you test for missing SQL values?', ['IS NULL', '= NULL', '== NULL', 'HAS NULL'], 0), ('Which clause is evaluated to filter rows before grouping?', ['WHERE', 'HAVING', 'ORDER BY', 'LIMIT'], 0)], 'sqljoin': [('Which join returns all rows from both sides when matched and unmatched?', ['FULL OUTER JOIN', 'INNER JOIN', 'CROSS JOIN', 'SELF JOIN'], 0), ('What is a join condition commonly based on?', ['Related columns', 'Matching table names only', 'Row order', 'Column formatting'], 0), ('What does CROSS JOIN produce?', ['Cartesian product', 'Only matching keys', 'Only left rows', 'Only distinct rows'], 0), ('What is a self join?', ['A table joined to itself', 'A table without a key', 'A join without ON', 'A join across databases only'], 0), ('Which keyword commonly specifies join matching?', ['ON', 'BY', 'IN', 'SET'], 0), ('What happens to unmatched right-side columns in a LEFT JOIN?', ['They are NULL', 'They are deleted', 'They become zero', 'The row is always removed'], 0), ('Which join returns only matching rows?', ['INNER JOIN', 'LEFT JOIN', 'FULL OUTER JOIN', 'CROSS JOIN'], 0), ('Why use table aliases in joins?', ['To make references shorter and clearer', 'To delete duplicate rows', 'To create indexes automatically', 'To change data types'], 0)], 'sqlgroup': [('Which aggregate returns the arithmetic mean?', ['AVG()', 'SUM()', 'MAX()', 'COUNT()'], 0), ('Which aggregate returns the largest value?', ['MAX()', 'MIN()', 'AVG()', 'COUNT()'], 0), ('Which aggregate returns the smallest value?', ['MIN()', 'MAX()', 'SUM()', 'AVG()'], 0), ('Which clause groups rows with equal values?', ['GROUP BY', 'ORDER BY', 'WHERE', 'LIMIT'], 0), ('Which clause filters groups after aggregation?', ['HAVING', 'WHERE', 'FROM', 'SELECT'], 0), ('What does SUM(price) calculate?', ['Total of price values', 'Average price', 'Number of rows', 'Largest price'], 0), ('Can COUNT(*) count rows containing NULL values in other columns?', ['Yes', 'No', 'Only if all columns are non-NULL', 'Only text rows'], 0), ('Which clause controls the final sort order?', ['ORDER BY', 'GROUP BY', 'HAVING', 'JOIN'], 0)], 'sqldesign': [('What is normalization intended to reduce?', ['Redundancy and update anomalies', 'Number of users', 'Query syntax', 'Network latency'], 0), ('What is a candidate key?', ['A minimal set of columns that uniquely identifies rows', 'Any non-unique column', 'A table name', 'A foreign key only'], 0), ('What does referential integrity help ensure?', ['Foreign-key references remain valid', 'All values are text', 'Tables have no indexes', 'Every query is sorted'], 0), ('What is a composite key?', ['A key made from multiple columns', 'A key with no columns', 'A password', 'A duplicate row'], 0), ('What does 1NF generally require?', ['Atomic column values and no repeating groups', 'Every table has two primary keys', 'No foreign keys', 'All columns are numeric'], 0), ('What is a relationship cardinality?', ['How many instances can relate', 'The number of SQL keywords', 'The file size', 'The query runtime'], 0), ('Why create an index?', ['To speed up certain data lookups', 'To replace all constraints', 'To store passwords', 'To remove table rows'], 0), ('What does a NOT NULL constraint enforce?', ['A column must have a value', 'Values must be unique', 'Values must be positive', 'A row must be sorted'], 0)], 'html': [('Which element defines the main heading?', ['<h1>', '<head>', '<title>', '<meta>'], 0), ('Which element creates a paragraph?', ['<p>', '<para>', '<text>', '<pg>'], 0), ('Which attribute provides alternative text for an image?', ['alt', 'href', 'srcset', 'titleonly'], 0), ('Which element creates an unordered list?', ['<ul>', '<ol>', '<li>', '<dl>'], 0), ('Which element contains page metadata and links to stylesheets?', ['<head>', '<footer>', '<main>', '<article>'], 0), ('Which attribute specifies an image source?', ['src', 'href', 'alt', 'action'], 0), ('Which semantic element represents navigation links?', ['<nav>', '<span>', '<b>', '<aside-text>'], 0), ('Which input type is intended for email addresses?', ['email', 'mailbox', 'textmail', 'address'], 0)], 'css': [('Which property changes text color?', ['color', 'font-style', 'background-image', 'text-align'], 0), ('Which property sets an element background color?', ['background-color', 'foreground', 'fill-text', 'shade'], 0), ('Which selector targets an element with id="main"?', ['#main', '.main', 'main()', '*main'], 0), ('Which property controls space inside an element border?', ['padding', 'margin', 'gap-outside', 'outline'], 0), ('Which property controls space outside an element border?', ['margin', 'padding', 'line-height', 'border-width'], 0), ('Which layout system uses display: flex?', ['Flexbox', 'Grid SQL', 'Floatbox', 'Inline table'], 0), ('What does a media query support?', ['Responsive styling by conditions such as viewport width', 'Database queries', 'JavaScript events', 'HTML validation only'], 0), ('Which property rounds element corners?', ['border-radius', 'corner-style', 'round-edge', 'radius-size'], 0)], 'js': [('Which keyword declares a variable that can be reassigned?', ['let', 'const', 'static', 'fixed'], 0), ('Which value represents an intentional absence of a value?', ['null', 'NaN', 'false', '0'], 0), ('Which operator compares value and type strictly?', ['===', '==', '=', '<>'], 0), ('Which method converts JSON text into a JavaScript value?', ['JSON.parse()', 'JSON.stringify()', 'JSON.read()', 'parse.HTML()'], 0), ('Which array method adds an item to the end?', ['push()', 'pop()', 'shift()', 'slice()'], 0), ('Which syntax creates an arrow function?', ['() => {}', 'function => ()', '-> ()', 'def ()'], 0), ('Which statement handles an exception?', ['try...catch', 'if...else', 'for...of', 'switch...case'], 0), ('What does document refer to in a browser?', ['The current HTML document', 'The browser history', 'The CSS file only', 'The server database'], 0)], 'dom': [('Which method selects the first element matching a CSS selector?', ['querySelector()', 'getAll()', 'selectFirst()', 'findByCSS()'], 0), ('Which property changes an element text content?', ['textContent', 'innerStyle', 'nodeTextValue', 'htmlText()'], 0), ('Which method creates a new DOM element?', ['createElement()', 'newNode()', 'makeTag()', 'appendElement()'], 0), ('Which method attaches a child node?', ['appendChild()', 'addNodeText()', 'insertCSS()', 'attachHTML()'], 0), ('Which method removes an event listener?', ['removeEventListener()', 'deleteListener()', 'stopEvent()', 'clearHandler()'], 0), ('What does classList.add() do?', ['Adds a CSS class', 'Adds a new HTML page', 'Creates a database class', 'Adds an event automatically'], 0), ('Which event commonly fires when a button is clicked?', ['click', 'hovered', 'submittext', 'presskeyonly'], 0), ('What is event bubbling?', ['An event propagates from a target toward ancestors', 'An event runs only on the window', 'An event is deleted', 'An event changes CSS automatically'], 0)], 'react': [('What syntax is commonly used to describe React UI?', ['JSX', 'SQL', 'XML Schema', 'Markdown only'], 0), ('Which hook manages state in a function component?', ['useState', 'useRoute', 'useClass', 'useHTML'], 0), ('What should a React component return?', ['A React element or null', 'A SQL query', 'A CSS file', 'A server socket'], 0), ('Why should list items have keys?', ['To help React identify items between renders', 'To encrypt item data', 'To style every item', 'To create routes'], 0), ('What is a prop?', ['Data passed to a component', 'A private database', 'A CSS selector', 'A browser event only'], 0), ('What does useEffect commonly handle?', ['Side effects', 'Declaring HTML tags', 'Creating SQL tables', 'Compiling CSS'], 0), ('How do you update state managed by useState?', ['Call its setter function', 'Change the state variable directly', 'Reload the browser only', 'Edit the DOM manually'], 0), ('What is a controlled input?', ['An input whose value is driven by React state', 'An input with no value', 'A disabled input only', 'An input controlled by CSS'], 0)], 'testbasic': [('What is verification?', ['Checking work products against specifications', 'Testing only after release', 'Measuring user satisfaction only', 'Deploying an application'], 0), ('What is validation?', ['Checking whether the product meets user needs', 'Checking code formatting only', 'Reviewing database indexes', 'Writing source code'], 0), ('What is a regression test?', ['A test that checks existing behavior after changes', 'A test of only new features', 'A test without expected results', 'A performance chart'], 0), ('What is the purpose of a test plan?', ['Describe testing scope, approach, resources, and schedule', 'Store application passwords', 'Replace requirements', 'Generate production code'], 0), ('What is an expected result?', ['The behavior the test should produce', 'The actual observed behavior', 'A defect priority', 'A test environment name'], 0), ('What is a smoke test?', ["A basic check that a build's critical functions work", 'A complete security audit', 'A test of only colors', 'A database backup'], 0), ('What is exploratory testing?', ['Learning and testing the product simultaneously', 'Executing only fixed scripts', 'Testing without observing results', 'Testing only source formatting'], 0), ('When is a test considered passed?', ['Actual result matches expected result', 'The tester ran it once', 'The app opened', 'No test data was used'], 0)], 'manual': [('What is a positive test case?', ['Uses valid input to verify expected behavior', 'Uses only invalid input', 'Checks server load only', 'Has no expected result'], 0), ('What is a negative test case?', ['Checks behavior with invalid or unexpected input', 'Tests only successful paths', 'Checks font size only', 'Runs without input'], 0), ('Why test boundary values?', ['Defects often occur at input limits', 'They always crash the system', 'They replace all other tests', 'They test only UI colors'], 0), ('What is a test data set?', ['Input values used during testing', 'A list of developers', 'A release note', 'A code branch'], 0), ('What is the purpose of a checklist?', ['Help ensure important checks are not missed', 'Automatically fix bugs', 'Replace all requirements', 'Measure internet speed'], 0), ('What should be recorded during test execution?', ['Actual result and pass/fail status', 'Only tester opinions', 'Only source code', 'Personal contact details'], 0), ('What is a precondition?', ['A condition that must be true before a test starts', 'The final test result', 'A bug severity', 'A release version'], 0), ('What is a postcondition?', ['The expected state after a test completes', 'A test input only', 'A browser setting', 'A test title'], 0)], 'bug': [('What is bug priority?', ['How soon a defect should be fixed', 'How much code it contains', 'Who found it', 'The number of screenshots'], 0), ('What is a bug title expected to be?', ['Short and descriptive', 'A full essay', 'A personal opinion', 'A password'], 0), ('Why include environment details in a bug report?', ['To help reproduce the issue', 'To assign salary', 'To change source control', 'To hide the defect'], 0), ('What is reproducibility?', ['Whether the issue can be triggered again', 'How severe the color is', 'How long the report is', 'Whether code compiles'], 0), ('What should expected and actual results show?', ['The difference between intended and observed behavior', 'Only the developer name', 'Only the test date', 'The release budget'], 0), ('Which attachment can help explain a visual defect?', ['A relevant screenshot', 'An unrelated document', 'A private password file', 'A random image'], 0), ('What is a blocker defect?', ['A defect preventing important testing or use from continuing', 'A cosmetic typo only', 'A feature request', 'A low-impact suggestion'], 0), ('When should a reported bug be retested?', ['After a fix is provided', 'Before it is reported', 'Only before development', 'Never'], 0)], 'api': [('What does HTTP 404 indicate?', ['Resource not found', 'Request succeeded', 'Server unavailable', 'Unauthorized'], 0), ('What does HTTP 500 generally indicate?', ['Internal server error', 'Success', 'Redirect', 'Bad request from client'], 0), ('Which part of an HTTP request commonly carries query parameters?', ['URL query string', 'Response body only', 'Status line', 'Cookie name only'], 0), ('What is an API response body?', ['Data returned by the server', 'The request URL', 'The HTTP method', 'The server hostname only'], 0), ('Which HTTP method is commonly used to update part of a resource?', ['PATCH', 'GET', 'HEAD', 'OPTIONS'], 0), ('What does a 401 status commonly mean?', ['Authentication is required or invalid', 'Resource was created', 'Request succeeded', 'Server redirected permanently'], 0), ('Why validate API response schema?', ['To check response structure and data types', 'To speed up the keyboard', 'To change server DNS', 'To generate UI colors'], 0), ('What is an API endpoint?', ['A specific URL where an API resource or operation is available', 'A database password', 'A test report format', 'A programming language'], 0)], 'auto': [('What is an automation test script?', ['Code that executes test steps', 'A manual test checklist only', 'A product requirement', 'A database backup'], 0), ('What is an assertion in pytest?', ['A check that verifies an expected condition', 'A browser window', 'A test data file only', 'A deployment command'], 0), ('Which pytest function name pattern is commonly discovered by default?', ['test_*', 'check-*', 'verify()', 'qa_*()'], 0), ('Why use explicit waits in browser automation?', ['Wait for a condition before continuing', 'Make every test run slower', 'Skip assertions', 'Close the browser immediately'], 0), ('What is a flaky test?', ['A test that passes or fails inconsistently', 'A test with no steps', 'A test that always passes', 'A manual-only test'], 0), ('What is a test fixture in pytest?', ['Reusable setup or teardown support', 'A production database table', 'A browser bookmark', 'A CSS component'], 0), ('Why keep automated tests independent?', ['To reduce order-dependent failures', 'To make them share hidden state', 'To avoid assertions', 'To skip cleanup'], 0), ('What is continuous integration commonly used for?', ['Automatically build and test code changes', 'Manually design logos', 'Replace version control', 'Store user passwords'], 0)],
'webhtml': [
    ('What does HTML define?', ['Page structure', 'Page color', 'Database tables', 'Server hardware'], 0),
    ('Which tag creates a heading?', ['<h1>', '<img>', '<table>', '<div>'], 0)
],
'webcss': [
    ('What does CSS control?', ['Page styling', 'Database', 'Server hardware', 'Python packages'], 0),
    ('Which selector targets a class?', ['.', '#', '@', '$'], 0)
],
'webjs': [
    ('What does JavaScript add to a webpage?', ['Interactivity', 'Database storage', 'Server hardware', 'File compression'], 0),
    ('Which keyword declares a variable?', ['let', 'SELECT', 'HTML', 'STYLE'], 0)
],
'webdom': [
    ('What does DOM stand for?', ['Document Object Model', 'Data Object Method', 'Digital Output Mode', 'Document Order Map'], 0),
    ('Which method selects an element by ID?', ['getElementById()', 'getDatabase()', 'getSQL()', 'getClassFile()'], 0)
],
'webreact': [
    ('React primarily uses what to build interfaces?', ['Components', 'SQL tables', 'Database queries', 'Python classes'], 0),
    ('What are props used for?', ['Passing data to components', 'Deleting files', 'Stopping servers', 'Styling databases'], 0)
]}

EXTRA_QUESTIONS.update({
    "webhtml": [
        ("Which tag creates the largest heading?", ["<h1>", "<h6>", "<p>"], 0),
        ("Which tag creates a paragraph?", ["<p>", "<div>", "<span>"], 0),
        ("Which tag creates a hyperlink?", ["<a>", "<link>", "<href>"], 0),
        ("Which attribute specifies a link destination?", ["src", "href", "alt"], 1),
        ("Which tag displays an image?", ["<img>", "<image>", "<picture>"], 0),
        ("Which tag creates an unordered list?", ["<ul>", "<ol>", "<li>"], 0),
        ("Which tag creates a table row?", ["<tr>", "<td>", "<th>"], 0),
        ("Which declaration defines an HTML5 document?", ["<!DOCTYPE html>", "<html5>", "<document>"], 0),
    ],
    "webcss": [
        ("Which property changes text color?", ["color", "font-size", "background"], 0),
        ("Which property changes background color?", ["background-color", "text-color", "border"], 0),
        ("Which selector targets an ID?", ["#id", ".id", "id"], 0),
        ("Which selector targets a class?", [".class", "#class", "class"], 0),
        ("Which property controls text size?", ["font-size", "font-style", "text-align"], 0),
        ("Which layout system uses rows and columns?", ["CSS Grid", "Float", "Inline"], 0),
        ("Which property adds space inside an element?", ["padding", "margin", "outline"], 0),
        ("Which property adds space outside an element?", ["margin", "padding", "width"], 0),
    ],
    "webjs": [
        ("Which keyword declares a block-scoped variable?", ["let", "print", "define"], 0),
        ("Which keyword declares a constant?", ["const", "varname", "static"], 0),
        ("Which symbol checks strict equality?", ["===", "=", "!="], 0),
        ("Which method prints output to the console?", ["console.log()", "print()", "echo()"], 0),
        ("Which keyword defines a function?", ["function", "func", "method"], 0),
        ("Which operator adds two numbers?", ["+", "*", "%"], 0),
        ("Which event occurs when a user clicks an element?", ["click", "hover", "load"], 0),
        ("Which value represents intentional absence of value?", ["null", "true", "false"], 0),
    ],
    "webdom": [
        ("Which method selects an element by ID?", ["getElementById()", "getElementsByClass()", "queryAll()"], 0),
        ("Which property changes an element's text?", ["textContent", "src", "href"], 0),
        ("Which method adds an event listener?", ["addEventListener()", "addEvent()", "listen()"], 0),
        ("Which method creates a new HTML element?", ["createElement()", "newElement()", "makeTag()"], 0),
        ("Which property changes HTML content?", ["innerHTML", "nodeName", "tagName"], 0),
        ("Which method removes an element?", ["remove()", "deleteNode()", "clearTag()"], 0),
        ("Which object represents the webpage?", ["document", "windowText", "browserPage"], 0),
        ("Which method selects the first matching CSS selector?", ["querySelector()", "querySelectorAll()", "getFirst()"], 0),
    ],
    "webreact": [
        ("What is a React component?", ["Reusable UI building block", "Database table", "CSS property"], 0),
        ("Which syntax describes React UI?", ["JSX", "SQL", "Markdown"], 0),
        ("Which hook manages component state?", ["useState", "useRoute", "useStyle"], 0),
        ("What are props used for?", ["Passing data to components", "Styling the browser", "Creating databases"], 0),
        ("What is the purpose of a key in rendered lists?", ["Identify list items", "Change text color", "Create routes"], 0),
        ("Which hook runs side effects?", ["useEffect", "useColor", "useHTML"], 0),
        ("How do you pass data to a component?", ["Through props", "Through SQL", "Through CSS selectors"], 0),
        ("What does React use to update the UI efficiently?", ["Virtual DOM", "Database index", "HTTP server"], 0),
    ],
})

EXTRA_QUESTIONS["webhtml"].extend([
    ("Which tag creates a form?", ["<form>", "<input>", "<section>"], 0),
    ("Which tag creates a line break?", ["<br>", "<hr>", "<break>"], 0),
])

EXTRA_QUESTIONS["webcss"].extend([
    ("Which property makes text bold?", ["font-weight", "font-size", "text-style"], 0),
    ("Which property aligns text?", ["text-align", "text-color", "font-family"], 0),
])

EXTRA_QUESTIONS["webjs"].extend([
    ("Which keyword handles errors?", ["try", "catch-only", "error"], 0),
    ("Which method converts a string to a number?", ["Number()", "String()", "Boolean()"], 0),
])

EXTRA_QUESTIONS["webdom"].extend([
    ("Which property changes an element's CSS class name?", ["className", "tagName", "nodeType"], 0),
    ("Which method adds a node to an element?", ["appendChild()", "removeChild()", "cloneNode()"], 0),
])

EXTRA_QUESTIONS["webreact"].extend([
    ("Which command creates a React project with Vite?", ["npm create vite", "python create react", "pip install react"], 0),
    ("Can React components be reused?", ["Yes", "No", "Only once"], 0),
])

def c(cid, name, pre, desc, page, task, *qs, subject="Python Programming"):
    notes = page if page.startswith(("http://", "https://")) else D + page

    return dict(
        id=cid,
        name=name,
        pre=pre,
        desc=desc,
        subject=subject,
        notes=notes,
        task=task,
        video="https://www.youtube.com/results?search_query=" + name.replace(" ", "+"),
        quiz=[
            dict(
                q=q,
                options=(o if len(o) == 4 else o + ["None of the above"]),
                answer=a
            )
            for q, o, a in (list(qs) + EXTRA_QUESTIONS[cid])
        ]
    )



CONCEPTS = [

    # PYTHON PROGRAMMING
    c("var", "Variables and Types", [], "python variables numbers strings data types", "introduction.html", "Convert Celsius to Fahrenheit.",
      ("Type of 3 / 2?", ["int", "float", "str"], 1),
      ("Which is valid?", ["2x", "my-x", "x_2"], 2)),

    c("cond", "Conditionals", ["var"], "python if else decisions boolean logic", "controlflow.html", "Print a grade for a mark.",
      ("Which tests equality?", ["==", "=", "=>"], 0),
      ("bool(0) is", ["True", "False", "Error"], 1)),

    c("loop", "Loops", ["cond"], "python for while iteration repetition", "controlflow.html", "Print a multiplication table.",
      ("list(range(3)) is", ["[1,2,3]", "[0,1,2]", "[0,1,2,3]"], 1),
      ("Which exits a loop?", ["break", "pass", "continue"], 0)),

    c("func", "Functions", ["loop"], "python reusable functions parameters return", "controlflow.html", "Write is_prime(n).",
      ("Keyword to define a function?", ["func", "function", "def"], 2),
      ("Without return, a function gives", ["None", "0", "False"], 0)),

    c("list", "Lists and Tuples", ["loop"], "python lists tuples sequences collections", "datastructures.html", "Find the second largest number.",
      ("Which is immutable?", ["list", "tuple", "set"], 1),
      ("[1,2,3][-1] is", ["1", "Error", "3"], 2)),

    c("dict", "Dictionaries", ["list"], "python dictionary key value lookup", "datastructures.html", "Count word frequency.",
      ("Dictionary keys must be", ["hashable", "strings", "sorted"], 0),
      ("d.get('z') when missing", ["KeyError", "None", "0"], 1)),

    c("file", "Files and Exceptions", ["func", "dict"], "python files csv reading writing exceptions", "errors.html", "Read a CSV file and handle missing files.",
      ("Which catches errors?", ["catch", "except", "rescue"], 1),
      ("with open() helps", ["Faster", "Encrypts", "Closes the file"], 2)),

    c("oop", "Object Oriented Programming", ["func", "dict"], "python classes objects inheritance", "classes.html", "Create a BankAccount class.",
      ("The constructor is", ["__init__", "__new_obj__", "start"], 0),
      ("self refers to", ["the class", "the instance", "the module"], 1)),

    # WEB DEVELOPMENT

    c("webhtml", "HTML Fundamentals", [], "html elements tags", "https://developer.mozilla.org/en-US/docs/Learn_web_development", "Create a webpage with headings and links.",
      subject="Web Development"),

    c("webcss", "CSS Styling", ["webhtml"], "css styling selectors layouts", "https://developer.mozilla.org/en-US/docs/Web/CSS", "Style your webpage.",
      subject="Web Development"),

    c("webjs", "JavaScript Fundamentals", ["webcss"], "javascript variables functions events", "https://developer.mozilla.org/en-US/docs/Web/JavaScript", "Add interactive buttons.",
      subject="Web Development"),

    c("webdom", "DOM Manipulation", ["webcss", "webjs"], "javascript dom manipulation", "https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model", "Change webpage content using JavaScript.",
      subject="Web Development"),

    c("webreact", "React Fundamentals", ["webdom"], "react components props state", "https://react.dev/learn", "Create a React component.",
      subject="Web Development"),

    c("web", "Flask Web Development", ["webreact"], "flask backend website api server", "venv.html", "Build a route that returns JSON.",
      ("Flask routes use", ["#route", "route()", "@app.route"], 2),
      ("HTTP method used to submit data", ["POST", "GET", "HEAD"], 0),
      subject="Web Development"),

    # AI AND MACHINE LEARNING
    c("ml", "Machine Learning Basics", [], "machine learning ai scikit learn prediction", "stdlib2.html", "Train a classifier on the Iris dataset.",
      ("A test set is used to", ["train", "evaluate", "clean"], 1),
      ("Predicting a category is", ["regression", "clustering", "classification"], 2),
      subject="AI & Machine Learning"),

    c("mlprep", "Data Preprocessing", ["ml"], "data preprocessing cleaning missing values encoding", "stdlib2.html", "Clean a dataset before training.",
      ("Missing values can be handled using", ["imputation", "compilation", "inheritance"], 0),
      ("Scaling changes", ["feature scale", "file name", "class name"], 0),
      subject="AI & Machine Learning"),

    c("dl", "Deep Learning", ["mlprep"], "deep learning neural networks layers", "stdlib2.html", "Build a simple neural network.",
      ("Neural networks contain", ["layers", "tables", "folders"], 0),
      ("A common activation function is", ["ReLU", "SQL", "HTML"], 0),
      subject="AI & Machine Learning"),

    c("nlp", "Natural Language Processing", ["mlprep"], "nlp text processing language ai", "stdlib2.html", "Build a basic text classifier.",
      ("NLP works with", ["text and language", "images only", "hardware"], 0),
      ("Tokenization means", ["splitting text", "deleting files", "training hardware"], 0),
      subject="AI & Machine Learning"),

    c("cv", "Computer Vision", ["dl"], "computer vision image classification object detection", "stdlib2.html", "Classify images using a trained model.",
      ("Computer vision works with", ["images", "databases only", "audio only"], 0),
      ("Object detection identifies", ["objects and locations", "passwords", "file sizes"], 0),
      subject="AI & Machine Learning"),

    # SQL AND DATABASE
    c("sqlbasic", "SQL Fundamentals", [], "sql database tables select insert update delete", "https://www.w3schools.com/sql/", "Create a student table and insert records.",
      ("Which retrieves data?", ["SELECT", "INSERT", "DELETE"], 0),
      ("Which adds records?", ["UPDATE", "INSERT", "DROP"], 1),
      subject="SQL & Database"),

    c("sqlwhere", "SQL Filtering and Sorting", ["sqlbasic"], "sql where order by distinct filtering", "https://www.w3schools.com/sql/", "Find students scoring above 70.",
      ("Which filters rows?", ["WHERE", "ORDER BY", "CREATE"], 0),
      ("Which sorts results?", ["GROUP BY", "ORDER BY", "INSERT"], 1),
      subject="SQL & Database"),

    c("sqljoin", "SQL Joins", ["sqlwhere"], "sql inner join left join right join tables", "https://www.w3schools.com/sql/sql_join.asp", "Join students and courses tables.",
      ("INNER JOIN returns", ["matching rows", "all rows from left", "all rows"], 0),
      ("LEFT JOIN keeps", ["all left table rows", "only right rows", "no rows"], 0),
      subject="SQL & Database"),

    c("sqlgroup", "SQL Grouping and Aggregates", ["sqlwhere"], "sql group by having count sum average", "https://www.w3schools.com/sql/", "Calculate average marks by course.",
      ("Which counts rows?", ["COUNT()", "SORT()", "JOIN()"], 0),
      ("Which groups records?", ["GROUP BY", "ORDER BY", "WHERE"], 0),
      subject="SQL & Database"),

    c("sqldesign", "Database Design", ["sqljoin", "sqlgroup"], "database design primary key foreign key normalization", "https://www.w3schools.com/sql/", "Design a normalized student database.",
      ("A primary key identifies", ["a row", "a database server", "a query"], 0),
      ("A foreign key creates", ["a relationship", "a new database", "a backup"], 0),
      subject="SQL & Database"),

    # FRONTEND DEVELOPMENT
    c("html", "HTML Fundamentals", [], "html elements tags forms semantic web", "https://developer.mozilla.org/en-US/docs/Learn_web_development", "Create a student registration page.",
      ("HTML stands for", ["HyperText Markup Language", "HighText Machine Language", "Home Tool Markup Language"], 0),
      ("Which creates a link?", ["<a>", "<p>", "<div>"], 0),
      subject="Frontend Development"),

    c("css", "CSS Styling", ["html"], "css selectors colors layouts styling", "https://developer.mozilla.org/en-US/docs/Web/CSS", "Style a registration page.",
      ("CSS controls", ["presentation", "database records", "server routes"], 0),
      ("Which selects a class?", [".name", "#name", "name()"], 0),
      subject="Frontend Development"),

    c("js", "JavaScript Fundamentals", ["html"], "javascript variables functions events programming", "https://developer.mozilla.org/en-US/docs/Web/JavaScript", "Add interactive form validation.",
      ("Which declares a block variable?", ["let", "print", "define"], 0),
      ("Which handles an event?", ["addEventListener", "SELECT", "CREATE"], 0),
      subject="Frontend Development"),

    c("dom", "DOM Manipulation", ["css", "js"], "javascript dom document elements events", "https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model", "Update page content using JavaScript.",
      ("DOM stands for", ["Document Object Model", "Data Object Method", "Digital Output Mode"], 0),
      ("Which selects an element by ID?", ["getElementById", "getDatabase", "querySQL"], 0),
      subject="Frontend Development"),

    c("react", "React Fundamentals", ["dom"], "react components props state frontend", "https://react.dev/learn", "Build a reusable React component.",
      ("React UI is built using", ["components", "database tables", "SQL joins"], 0),
      ("Props are used to", ["pass data", "delete files", "create servers"], 0),
      subject="Frontend Development"),

    # SOFTWARE TESTING
    c("testbasic", "Software Testing Fundamentals", [], "software testing qa verification validation", "https://www.geeksforgeeks.org/software-testing/", "Write test cases for a login page.",
      ("Testing helps find", ["defects", "database passwords", "design colors"], 0),
      ("A test case contains", ["steps and expected results", "only code", "only screenshots"], 0),
      subject="Software Testing"),

    c("manual", "Manual Testing", ["testbasic"], "manual testing test scenarios test execution", "https://www.geeksforgeeks.org/software-testing/", "Test a registration form manually.",
      ("A test scenario describes", ["what to test", "how to compile", "how to deploy"], 0),
      ("Expected result means", ["intended outcome", "actual defect", "test environment"], 0),
      subject="Software Testing"),

    c("bug", "Bug Reporting", ["manual"], "bug reporting defect severity priority reproduction", "https://www.geeksforgeeks.org/software-testing/", "Write a clear bug report.",
      ("Severity describes", ["impact of defect", "developer name", "test date"], 0),
      ("A bug report should include", ["reproduction steps", "personal opinions", "unrelated details"], 0),
      subject="Software Testing"),

    c("api", "API Testing", ["testbasic"], "api testing http requests responses status codes", "https://www.postman.com/learning-center/", "Test a REST API endpoint.",
      ("HTTP 200 usually means", ["success", "not found", "server error"], 0),
      ("POST is commonly used to", ["submit data", "retrieve only", "sort records"], 0),
      subject="Software Testing"),

    c("auto", "Test Automation", ["bug", "api"], "test automation selenium pytest scripts", "https://docs.pytest.org/", "Automate a simple browser test.",
      ("Pytest is used for", ["testing", "database hosting", "image editing"], 0),
      ("Automation is useful for", ["repeated tests", "removing all testing", "writing requirements"], 0),
      subject="Software Testing"),
]
