Travail Rémi BRAEM Master 2 TNSID

Afin de build mon application, il faut tout d'abord aller dans le dossier "back" et faire un "docker compose up -d", le "-d" permettra de mettre l'application dans le deamon en arrière plan.



Grâce à cela, vous aurez accès à l'API Flask de Python ainsi qu'à une BDD Redis stockant le numéro d'incréementation.

Cette image de l'API Flask a été créées à partir du dockerfile se trouvant dans le même fichier notamment avec la commande "docker build -t docker.io/lamino526/api-flask:latest".

Cette image a par la suite été mis en ligne sur docker hub via la commande "docker login" puis "docker push".

Vous pouvez faire des tests de l'API via le port 5000 de votre localhost et en utilisant les méthodes GET, POST.

Par la suite, vous pouvez désormais mettre en place le l'affichage de l'application via le dossier "Front" et en composant la commande "docker compose up -d".
Le front de mon application utilise VueJS.

L'image de ce front a été générée à partir du dockerfile en faisant un "docker build -t docker.io/lamino526/mon-app:latest". Ce dockerfile se base sur la documentation officielle de vue : https://v2.fr.vuejs.org/v2/cookbook/dockerize-vuejs-app.html.

Grâce à cela, vous pouvez désormais vous rendre dans l'application dont le front est en lien avec le back via votre localhost dans le port :8080. 

Il vous suffira maintenant de faire les tests via les boutons misent en placent
