# Kubernetes Init Container Demo

This project demonstrates the use of an Init Container in Kubernetes.

## 🧪 What it Does

- An Init Container (`busybox`) waits for a MySQL service (`mysql-service`) to be reachable on port 3306.
- Once the DB is reachable, the main container (`nginx`) starts.

## 🚀 How to Use

1. Make sure you're connected to a Kubernetes cluster (e.g. `minikube` or `kind`).
2. Apply the pod:

```bash
kubectl apply -f pod.yaml
