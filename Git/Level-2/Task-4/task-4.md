# Git Manage Remotes

The xFusionCorp development team added updates to the project that is maintained under /opt/blog.git repo and cloned under /usr/src/kodekloudrepos/blog. Recently some changes were made on Git server that is hosted on Storage server in Stratos DC. The DevOps team added some new Git remotes, so we need to update remote on /usr/src/kodekloudrepos/blog repository as per details mentioned below:


a. In /usr/src/kodekloudrepos/blog repo add a new remote dev_blog and point it to /opt/xfusioncorp_blog.git repository.


b. There is a file /tmp/index.html on same server; copy this file to the repo and add/commit to master branch.


c. Finally push master branch to this new remote origin.

```bash
thor@jumphost ~$ ssh natasha@ststor01
The authenticity of host 'ststor01 (10.244.234.223)' can't be established.
ED25519 key fingerprint is SHA256:yEyN8qvzhNxfcKVE+H05zwQPmQMKCXj4JyGWuOP1HIg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added 'ststor01' (ED25519) to the list of known hosts.
natasha@ststor01's password: 
[natasha@ststor01 ~]$ cd /usr/src/kodekloudrepos/blog
[natasha@ststor01 blog]$ ls
info.txt
[natasha@ststor01 blog]$ git branch
fatal: detected dubious ownership in repository at '/usr/src/kodekloudrepos/blog'
To add an exception for this directory, call:

        git config --global --add safe.directory /usr/src/kodekloudrepos/blog
[natasha@ststor01 blog]$ git branch -a
fatal: detected dubious ownership in repository at '/usr/src/kodekloudrepos/blog'
To add an exception for this directory, call:

        git config --global --add safe.directory /usr/src/kodekloudrepos/blog
[natasha@ststor01 blog]$ sudo git remote add dev_blog /opt/xfusioncorp_blog.git
[natasha@ststor01 blog]$ sudo git remote -v
dev_blog        /opt/xfusioncorp_blog.git (fetch)
dev_blog        /opt/xfusioncorp_blog.git (push)
origin  /opt/blog.git (fetch)
origin  /opt/blog.git (push)
[natasha@ststor01 blog]$ sudo git checkout master
Already on 'master'
Your branch is up to date with 'origin/master'.
[natasha@ststor01 blog]$ sudo cp /tmp/index.html .
[natasha@ststor01 blog]$ sudo git add index.html
[natasha@ststor01 blog]$ sudo git commit -m "Add index.html to master"
[master 0bf698a] Add index.html to master
 1 file changed, 10 insertions(+)
 create mode 100644 index.html
[natasha@ststor01 blog]$ sudo git push dev_blog master
Enumerating objects: 6, done.
Counting objects: 100% (6/6), done.
Delta compression using up to 16 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (6/6), 589 bytes | 589.00 KiB/s, done.
Total 6 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To /opt/xfusioncorp_blog.git
 * [new branch]      master -> master
[natasha@ststor01 blog]$ sudo git status
On branch master
Your branch is ahead of 'origin/master' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
[natasha@ststor01 blog]$ sudo git log -n 2
commit 0bf698a61b3a1348b25c7f49b3cec70f978bdf76 (HEAD -> master, dev_blog/master)
Author: Admin <admin@kodekloud.com>
Date:   Thu Dec 17 15:15:31 2026 +0000

    Add index.html to master

commit cb011b60acd89a0da724b8fbe5fbba3746a0429e (origin/master)
Author: Admin <admin@kodekloud.com>
Date:   Thu Dec 17 15:10:33 2026 +0000

    initial commit
[natasha@ststor01 blog]$ 
```