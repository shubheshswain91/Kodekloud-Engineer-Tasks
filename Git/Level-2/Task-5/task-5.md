# Git Revert Some Changes

The Nautilus application development team was working on a git repository /usr/src/kodekloudrepos/ecommerce present on Storage server in Stratos DC. However, they reported an issue with the recent commits being pushed to this repo. They have asked the DevOps team to revert repo HEAD to last commit. Below are more details about the task:


In /usr/src/kodekloudrepos/ecommerce git repository, revert the latest commit ( HEAD ) to the previous commit (JFYI the previous commit hash should be with initial commit message ).


Use revert ecommerce message (please use all small letters for commit message) for the new revert commit.



```bash
thor@jumphost ~$ ssh natasha@ststor01
The authenticity of host 'ststor01 (10.244.97.158)' can't be established.
ED25519 key fingerprint is SHA256:yEyN8qvzhNxfcKVE+H05zwQPmQMKCXj4JyGWuOP1HIg.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added 'ststor01' (ED25519) to the list of known hosts.
natasha@ststor01's password: 
[natasha@ststor01 ~]$ cd /usr/src/kodekloudrepos/ecommerce
[natasha@ststor01 ecommerce]$ sudo git log --oneline
d7dcfb4 (HEAD -> master, origin/master) add data.txt file
6442064 initial commit
[natasha@ststor01 ecommerce]$ sudo git revert -n HEAD
[natasha@ststor01 ecommerce]$ sudo git commit -m "revert ecommerce"
[master b8a51f2] revert ecommerce
 1 file changed, 1 insertion(+)
 create mode 100644 info.txt
[natasha@ststor01 ecommerce]$ sudo git log -n 3
commit b8a51f24dbc0bd492e81b7b3a32b7523a7eb8f66 (HEAD -> master)
Author: Admin <admin@kodekloud.com>
Date:   Thu Dec 17 15:23:40 2026 +0000

    revert ecommerce

commit d7dcfb4cf569d2b674b861756208c39fed553de5 (origin/master)
Author: Admin <admin@kodekloud.com>
Date:   Thu Dec 17 15:21:18 2026 +0000

    add data.txt file

commit 6442064c10761aa9ea749112b80495a6574fb6cb
Author: Admin <admin@kodekloud.com>
Date:   Thu Dec 17 15:21:18 2026 +0000

    initial commit
[natasha@ststor01 ecommerce]$ sudo git status
On branch master
Your branch is ahead of 'origin/master' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        ecommerce.txt

nothing added to commit but untracked files present (use "git add" to track)
[natasha@ststor01 ecommerce]$ 
```