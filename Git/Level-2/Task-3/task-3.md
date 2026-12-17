# Git Merge Branches

The Nautilus application development team has been working on a project repository /opt/demo.git. This repo is cloned at /usr/src/kodekloudrepos on storage server in Stratos DC. They recently shared the following requirements with DevOps team:



Create a new branch devops in /usr/src/kodekloudrepos/demo repo from master and copy the /tmp/index.html file (present on storage server itself) into the repo. Further, add/commit this file in the new branch and merge back that branch into master branch. Finally, push the changes to the origin for both of the branches.


```bash
thor@jumphost ~$ ssh natasha@ststor01
The authenticity of host 'ststor01 (10.244.29.222)' can't be established.
ED25519 key fingerprint is SHA256:yEyN8qvzhNxfcKVE+H05zwQPmQMKCXj4JyGWuOP1HIg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added 'ststor01' (ED25519) to the list of known hosts.
natasha@ststor01's password: 
[natasha@ststor01 ~]$ cd /usr/src/kodekloudrepos/demo
[natasha@ststor01 demo]$ sudo git checkout master
Already on 'master'
Your branch is up to date with 'origin/master'.
[natasha@ststor01 demo]$ ls
info.txt  welcome.txt
[natasha@ststor01 demo]$ sudo git pull origin master
From /opt/demo
 * branch            master     -> FETCH_HEAD
Already up to date.
[natasha@ststor01 demo]$ ls
info.txt  welcome.txt
[natasha@ststor01 demo]$ sudo git checkout -b devops
Switched to a new branch 'devops'
[natasha@ststor01 demo]$ sudo cp /tmp/index.html .
[natasha@ststor01 demo]$ sudo git add index.html
[natasha@ststor01 demo]$ sudo git commit -m "Add index.html to devops branch"
[devops f849845] Add index.html to devops branch
 1 file changed, 1 insertion(+)
 create mode 100644 index.html
[natasha@ststor01 demo]$ ls
index.html  info.txt  welcome.txt
[natasha@ststor01 demo]$ sudo git checkout master
Switched to branch 'master'
Your branch is up to date with 'origin/master'.
[natasha@ststor01 demo]$ sudo git merge devops
Updating 567b9b4..f849845
Fast-forward
 index.html | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 index.html
[natasha@ststor01 demo]$ sudo git push origin master
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Delta compression using up to 16 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 343 bytes | 343.00 KiB/s, done.
Total 3 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To /opt/demo.git
   567b9b4..f849845  master -> master
[natasha@ststor01 demo]$ sudo git push origin devops
Total 0 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To /opt/demo.git
 * [new branch]      devops -> devops
[natasha@ststor01 demo]$ sudo git branch -a
  devops
* master
  remotes/origin/devops
  remotes/origin/master
[natasha@ststor01 demo]$ sudo git status
On branch master
Your branch is up to date with 'origin/master'.

nothing to commit, working tree clean
[natasha@ststor01 demo]$ 
```