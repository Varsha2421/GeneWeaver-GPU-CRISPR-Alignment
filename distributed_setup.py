
try:
    import dask
    from dask.distributed import Client, LocalCluster

    print("Dask is installed successfully!")

    cluster = LocalCluster(
        n_workers=2,
        threads_per_worker=1,
        dashboard_address=None
    )

    client = Client(cluster)

    print("Distributed processing is ready!")
    print("Cluster information:")
    print(client)

    client.close()
    cluster.close()

except ImportError:
    print("Dask is not installed.")
    print("Install it using: pip install 'dask[distributed]'")
