# Standby Cluster

We have a standby cluster currently residing in the `CIIP` namespace. This standby cluster uses the <a href="https://access.crunchydata.com/documentation/postgres-operator/latest/tutorials/backups-disaster-recovery/disaster-recovery#streaming-standby-with-an-external-repo" target="_blank" rel="noopener noreferrer">
Streaming Standby with an External Repo
</a> configuration. This allows us to have high availability and reliability in case a disaster happens in our primary cluster which is currently in the `BCIERS` namespace. With the standby, we reduce a potential of up to 4 hours worth of data.

## Details of the chart

### Streaming Standby

The chart is a simple crunchyDB Postgres Cluster. To make it a streaming standby, we add this to spec:

```
standby:
    enabled: true
    host: {{ chart name }}.{{ source namespace }}.svc.cluster.local
    port: database-port-number
```

This is all crunchy db needs to recognize that the cluster is a standby. To authenticate with the primary cluster, the standby needs these two secrets

```
customTLSSecret:
    name: cluster cert secret pulled from oc
customReplicationTLSSecret:
    name: replication cert secret pulled from oc
```

### External Repo

Then there's the additional External Repo part which will recover from pgBackRest if the streaming falls behind. This is done by setting

```
    pgbackrest:
      repos:
      - name: example-repo-name
        gcs:
          bucket: {{ source namespace backup names }}
      configuration:
      - configMap:
          name: {{ full name }}-pgbackrest
      - secret:
          name: gcp-{{ source namespace backup account key }}
          items:
            - key: (secret pulled from oc).json
              path: (secret pulled from oc).json
```

and adding this to the standby block:

```
repoName: example-repo-name
```

## How to promote the cluster

If the primary cluster blows up, only a few steps are needed to get the database back online quick.

1. Firstly we have to ensure that the primary cluster is shutdown completely before promoting the standby, otherwise we could create a split-brain situation where two primaries are attempting to write to the backup repo.
   1. In the primary namespace, currently `BCIERS`, use search to look through the PostgresClusters. Access the `cas-obps-postgres` cluster's yaml. Or use the terminal command
   ```
   oc edit postgrescluster cas-obps-postgres -n <primary-namespace>
   ```
   2. In spec: add
   ```
   shutdown: true
   ```
   3. Wait for the pgha pods to disappear before moving on
2. Now we simply flip a switch in the standby cluster and crunchyDB knows what to do from there to promote it
   1. In the standby namespace, currently `CIIP`, use search to look through the PostgresClusters. Access the `cas-obps-postgres` yaml (it's the same name as the primary to allow for upgrading later). Once again you can use the terminal command instead with the standby namespace instead
   ```
   oc edit postgrescluster cas-obps-postgres -n <standby-namespace>
   ```
   2. In spec, flip standby: enabled: to false, it will look like this when you save it:
   ```
   standby:
       enabled: false
       host: {{ chart name }}.{{ source namespace }}.svc.cluster.local
       port: database-port-number
       repoName: repo1
   ```
   3. Go to the associated postgres pod and watch the logs until you get messages saying `"I am (pod-name), the leader with the lock"`. You can also watch it with
   ```
   oc get pods -n <standby-namespace>
   oc logs -f <standby-pod-name>
   ```
3. Once the standby is considered the primary, we must point the backend to the correct backend
   1. Go to the secret `cas-obps-postgres-pguser-registration` and create a new value if `standby-host` doesn't exist with the value of `cas-obps-postgres-primary.{ standby namespace }-{ environment }.svc`
   2. Go to the namespace with the hosted backend's backend at `cas-bciers-backend` and head to environment
   3. Change `DB_HOST` to `standby-host` and wait for the pods to roll down and back up. When the connections are all back up everything should be golden.
4. The primary cluster can be deleted and a new standby can be made in a different namespace (including the original namespace)

## How to replace the promoted standby when issue is fixed

With the way we set it up, the primary upgrades on top and replaces the standby cluster. One reason for this was to prepare for the database move to the CIIP namespace. The upgrade would create all the additionals that are not included in the standby such as pgbackrest, the replicas, etc...

### A helm upgrade into the promoted standby's namespace

1. We have a variable object in values.yaml called `standby` and it has `isStandby` set to true by default for when we want to create the standby from the start. It looks like this by default:
   ```
   standby:
       deployed: false
       isStandby: true
       namespacePrefix: { standby namespace prefix }
   ```
   In order to upgrade back to the primary rather than a standby, all the charts that were omitted when isStandby was set to true need to be brought back in, so set it to `false`. We also make sure `standby.deployed` is set to true so it knows to override and create the right network policies.
2. Environment variables need to be set in .env/your local terminal environment
   1. Specifically `ENVIRONMENT`, `GGIRCS_NAMESPACE_PREFIX`, `OBPS_NAMESPACE_PREFIX`, `GGIRCS_NAMESPACE_PREFIX`,`STANDBY_NAMESPACE_PREFIX`
3. Makefile needs to be updated to build to the right namespace now
   1. Ensure `standby.namespacePrefix`/`STANDBY_NAMESPACE_PREFIX` and `SOURCE_NAMESPACE` are correct. When overriding these should be the same.
4. It is recommended to dry run at this point by simply uncommenting it in the makefile function.
5. `make install` will helm upgrade, overriding the standby cluster.
6. Then we would just have to double check and fix as we go
