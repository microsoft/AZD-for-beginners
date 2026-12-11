# 6. Αποδόμηση υποδομής

> [!TIP]
> **ΣΤΟ ΤΕΛΟΣ ΑΥΤΗΣ ΤΗΣ ΕΝΟΤΗΤΑΣ ΘΑ ΜΠΟΡΕΙΤΕ ΝΑ:**

    - [ ] Understand the importance of resource cleanup and cost management
    - [ ] Use `azd down` to deprovision infrastructure safely
    - [ ] Recover soft-deleted Azure AI Services if needed
    - [ ] **Lab 6:** Clean up Azure resources and verify removal

---

## Ασκήσεις μπόνους

Πριν αποδομήσουμε το έργο, αφιερώστε λίγα λεπτά για να εξερευνήσετε ελεύθερα.

> [!NOTE]
> **Δοκιμάστε αυτές τις προτάσεις εξερεύνησης**

    **Experiment with GitHub Copilot:**
    
    1. Ask: `What other AZD templates could I try for multi-agent scenarios?`
    2. Ask: `How can I customize the agent instructions for a healthcare use case?`
    3. Ask: `What environment variables control cost optimization?`
    
    **Explore the Azure Portal:**
    
    1. Review Application Insights metrics for your deployment
    2. Check the cost analysis for resources provisioned
    3. Explore the Microsoft Foundry portal agent playground one more time

---

## Κατάργηση παροχής υποδομής

> [!WARNING]
> **Αν ολοκληρώσατε επίσης την άσκηση με τον φιλοξενούμενο παράγοντα GA**

    Check that exercise's environment separately. For a new Foundry project created by its AZD environment, `azd down` deletes the resource group and everything in it. For a reused Foundry project, it leaves the project, hosted agent, and other resources in place; remove only unwanted resources you own separately. Do not delete a shared project or resource group to clean up one agent. See the [hosted-agent cleanup guidance](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources).

1. Η αποδόμηση της υποδομής είναι τόσο εύκολη όσο:
      
      ```bash title="" linenums="0"
      azd env list
      azd show
      azd down
      ```
1. Επιβεβαιώστε το επιλεγμένο περιβάλλον και εξετάστε τους πόρους που πρόκειται να διαγραφούν. Αυτό καταργεί πόρους Azure και μπορεί να καταστρέψει δεδομένα. Διατηρήστε το μήνυμα επιβεβαίωσης για αυτήν τη ροή εργασίας εκμάθησης. Μόλις ολοκληρωθεί, θα δείτε έξοδο παρόμοια με την εξής:
      
      ```text title="" linenums="0"
      ? Total resources to delete: 11, are you sure you want to continue? Yes
      Deleting your resources can take some time.
      (✓) Done: Deleted resource group rg-nitya-mshack-azd

      SUCCESS: Your application was removed from Azure in 11 minutes 4 seconds.
      ```

1. Επαληθεύστε τη διαγραφή στην πύλη και ελέγξτε για πόρους εκτός του πεδίου εφαρμογής της ανάπτυξης. Η αναφορά κόστους και οι ενημερώσεις ποσοστώσεων ενδέχεται να καθυστερήσουν. Η τοπική διαμόρφωση `.azure` παραμένει, εκτός αν την καταργήσετε ρητά.

1. Η επιλογή `azd down --purge` ζητά επιπλέον την οριστική διαγραφή υποστηριζόμενων πόρων που έχουν διαγραφεί προσωρινά. Χρησιμοποιήστε την μόνο όταν δεν απαιτείται ανάκτηση και κατανοείτε τις πολιτικές διατήρησης/προστασίας από εκκαθάριση. Δεν εγγυάται την άμεση αποδέσμευση ποσοστώσεων.

1. Μην κάνετε νέα ανάπτυξη μόνο και μόνο για να επαληθεύσετε τον καθαρισμό. Μια μεταγενέστερη σκόπιμη ενέργεια `azd up` μπορεί να αναδημιουργήσει πόρους χρησιμοποιώντας τις τοπικές εισόδους που έχουν απομείνει και να επιφέρει ξανά χρεώσεις. Οι ενημερώσεις μοντέλου συνήθως χρησιμοποιούν υποστηριζόμενες αλλαγές παροχής, όχι αποδόμηση.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->