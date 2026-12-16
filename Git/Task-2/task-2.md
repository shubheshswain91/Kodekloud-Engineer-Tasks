# Clone Git Repository on Storage Server

The DevOps team established a new Git repository last week, which remains unused at present. However, the Nautilus application development team now requires a copy of this repository on the Storage Server in the Stratos DC. Follow the provided details to clone the repository:



The repository to be cloned is located at /opt/blog.git


Clone this Git repository into the /usr/src/kodekloudrepos directory, so that the cloned (non-bare) repository is at /usr/src/kodekloudrepos/blog.


Perform this task as the natasha user: the cloned repository must be owned by natasha, so do not clone it with sudo or as root. Ensure that no modifications are made to the source repository or existing directories, such as changing permissions or making unauthorized alterations.

![alt text](image.png)

