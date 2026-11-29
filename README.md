# tp5python



### Exercice 1 : Gestion d'un compte bancaire

<img width="364" height="38" alt="image" src="https://github.com/user-attachments/assets/464bde95-7566-48f6-b098-d3c2644b2c04" />


Dans cet exercice, j'ai créé une exception personnalisée `SoldeInsuffisantException` pour gérer les erreurs liées aux retraits bancaires. J'ai développé une classe `CompteBancaire` contenant les méthodes de dépôt, de retrait et d'affichage du solde. Lorsqu'un retrait dépasse le solde disponible, une exception personnalisée est levée et interceptée avec `try/except`.

### Exercice 2 : Gestion des réservations


<img width="314" height="26" alt="image" src="https://github.com/user-attachments/assets/221c287e-d951-4ebd-87c4-8da25e1a5d5d" />


Dans cet exercice, j'ai créé une hiérarchie d'exceptions personnalisées pour gérer les erreurs liées aux réservations. La classe `ReservationException` est la classe mère des exceptions `CapaciteDepasseeException`, `NombreInvalideException` et `NomClientInvalideException`. J'ai ensuite développé une classe `Evenement` permettant de réserver des places tout en vérifiant les informations du client, le nombre de places demandé et la capacité disponible.

### Exercice 3 : Import CSV sécurisé

****<img width="433" height="67" alt="image" src="https://github.com/user-attachments/assets/c7a96d72-a9db-460c-bb3d-20289fe21c6d" />


<img width="277" height="17" alt="image" src="https://github.com/user-attachments/assets/c4701f9d-14cb-4f66-a531-ad2c86ad3f87" />


Dans cet exercice, j'ai développé un système d'importation sécurisé de fichiers CSV à l'aide d'exceptions personnalisées. J'ai créé une hiérarchie d'exceptions pour gérer les fichiers introuvables, les lignes invalides et les prix incorrects. La fonction `charger_csv()` vérifie le format des lignes et la validité des prix avant de retourner une liste de dictionnaires. J'ai également utilisé `try/except` dans le programme principal et créé des tests unitaires avec le module `unittest` pour vérifier le bon fonctionnement du système.
