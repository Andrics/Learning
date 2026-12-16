16-12-2026
We have a lot of interfaces, but they are specialized, you can only do tasks in them that were meant to be done in them.
Shell = Where you give cmds, it gives outputs.
"Terminal"  
Computers ship with some kind of shell/terminal
This courses will focus on bash and by extension, zsh.
[jon@xos:~]$
Username = jon
hostname = xos
:~ = location I'm at in the files system (Home directory)
$ = Not the root user (admin user)

date -> current date
echo -> outputs the input given
argmument parsing -> Take the user inputed text/string, split it using whitespace boundaries, each separated word is one argument.
"hello world" -> 1 argument
hello world -> 2 arguments
\\\\ escaping

man -> manual of a "program"
Could do --help or -h
cd -> change directory

cd /bin
[jon@xos:/bin]$
relative path -> without the inital / you can cd into a folder by just typing the name
cd .. -> parent directory, one level up
you can chain these, example in video -> cd bin/../bin/././../bin
tab = autocomplete
What else is available? How does the shell know what to run?
$Path
echo $PATH
to find out specific path of a specific program -> which
You could also do which which
To see all copies which -a [Program]
Shell will execute first one in order
-a -> print all matching exe's paths
ls [Can pass path here] -> list program that lists contents of a directory
cat -> print out contents of a file
sort -> prints out data of a file sorted
uniq -> prints out data as well but removes consecutive duplicates only.
sort -u -> does both
head -n1 -> prints the first lines of a while
tails -n1 -> reverse of head

grep -> Search. Arguments = Pattern + File | List of files
-r -> recursive, go deeply in all the nested folders

sed -i 's.grep/jon/g' */*.md
sed -> program -> line editor, allows changing lines of file
-i -> in place replacement, no new files
s -> Substitute
g -> Global
*/*.md -> glob, not a program, way to write a pattern of a path
Glob = /*{}?
's.grep/jon/g' -> regular expression, supported by grep
find -> finds files
find ~/Downloads -type f -name "*.zip" -mtime
-type f = type file
-mtime = last modified a month ago
-mtime +30 = at least a month old
other args = 
-size +100M
-exec -> for each file that match, run the following arguments.
ls -lh
-l -> Give more info about file
-h -> Print size of file with human readable notation
{} -> Replaced by all the paths found
\; -> Marks end of list of arguments
rm -> removes files

find . -name "*.md" -exec grep -l "TODO" {} \;
Translation = "Find in the current directory, any md file, then for each one find "TODO", print the name of the md file"

find is by default recursive
can be limited by -maxdepth (number [levels of nested folder to go into]))

awk -> parsing files
Split files by whitespace (unless explicity stated otherwise)
example a file 'data' has

a b c
d e f
g h i

awk '{print $2}' data

$2 -> second field

this will print out 
b
e
h
if = awk -F, '{print $2}' data
turns into a csv parser, separated by commas.
Since file has no commas, it will print as is.

ssh -> Way to run a command on a remote machine -> next lecture
| (pipe) -> Run the left, take it's output, forward it to the program to the right

date >thedate.txt
> -> write into a file in this context
>> -> append, add in new line

Confusion between cat thedate.txt and cat < thedate.txt
Without < -> User hands the file over to cat
With < -> Terminal looks for the file and hands it to cat

Conditionals -> if grep 2026 thedate.txt;
then echo "it's 2026; fi
Loops -> while grep 2026 thedate.txt;
do echo "it's 2026; done
you can add sleep 10 -> adds delay to every iteration in this context

for varname in a b c d; do echo "$varname"; done
for varname in $(seq 1 10); do echo "$varname"; done
$() -> Run the program in the paranthesis, replace this whole thing with output of that program

seq -> prints out number in a sequence.
seq 1 2 10, prints with increments of 2

if test or [
if [ "hello" = "world" ]; then echo "Equal"; else echo "not Equal"; fi

if [ -f thedate.txt ]; then echo "thedate exists"; else echo "file does not exist"; fi

if is not a program, | is not a program, cd is not a program.
They are commands built into the shell.

if [[]] built in version of test (lecturer says we're not getting into it)

You can make a bash file with all the commands instead of just typing everything in terminal

#!/bin/bash(or just sh) -> needed at the top

#!/bin/sh (Bourne / POSIX Shell)	
#!/bin/bash (Bourne Again Shell)

Could use other languages:
#!/usr/bin/python

to run -> ./lecture.sh
but this won't run unless you give it execute permissions
r = read
w = write
x = execute

chmod +x lecture.sh
./ -> safety reasons, without picking a specific file from a path it could execute a similar file with another name.
