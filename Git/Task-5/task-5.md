# Delete Git Branch

The Nautilus developers are engaged in active development on one of the project repositories located at /usr/src/kodekloudrepos/news. During testing, several test branches were created, and now they require cleanup. Here are the requirements provided to the DevOps team:



On the Storage server in Stratos DC, delete a branch named xfusioncorp_news from the /usr/src/kodekloudrepos/news Git repository.


![alt text](image.png)


Delete the remote branch (if listed under remotes/origin/xfusioncorp_news):
If git branch -a showed the branch on origin, remove it from the remote repository as well so it doesn't get re-fetched.bash
sudo git push origin --delete xfusioncorp_news