# Kubernetes Beginner Project on kind (NodePort + Debugging)


This repository contains a **basic Kubernetes project** that I built while learning Kubernetes on a **local kind (Kubernetes in Docker) cluster**.

The goal of this project was not just to deploy an application, but to **understand how Kubernetes components work together in real scenarios**, including the issues and debugging steps that beginners commonly face.

---

## 🚀 Project Overview

In this project, I deployed a **simple static website** using Nginx on Kubernetes and exposed it using a **NodePort service**.

### Technologies Used
- Kubernetes
- kind (Kubernetes in Docker)
- Nginx
- ConfigMap
- Deployment
- NodePort Service
---

## 🧪 What I Implemented

### 1️⃣ ConfigMap
- Stored the HTML content of the website
- Mounted it inside the Nginx container
- Helped me understand configuration separation in Kubernetes

### 2️⃣ Deployment
- Created an Nginx deployment with **2 replicas**
- Learned how ReplicaSets manage Pods automatically
- Verified self-healing by deleting Pods manually

### 3️⃣ NodePort Service
- Exposed the application outside the cluster
- Learned how Services route traffic to Pods using labels

---

## ✅ What Worked Correctly

- Pods were running successfully
- Deployment and ReplicaSet were healthy
- Service was created with the correct NodePort
- Endpoints were properly mapped to Pods

At this stage, everything looked correct from a Kubernetes perspective.

---

## ❌ Issue Faced (Important Learning)

Even after:
- Pods running
- Deployment healthy
- NodePort service created

👉 **The application did NOT open in the browser using:**

http://localhos:<nodePort>


This was confusing at first and looked like a configuration issue.

---

## 🔍 Root Cause (Key Learning)

This project was running on a **local kind cluster**, where:
- Kubernetes nodes run **inside Docker containers**
- NodePort exposes the service on the **Kubernetes node**
- The node itself is **not the local machine**

So:
> NodePort was working correctly, but it was exposed on the container network, not directly on `localhost`.

This is **expected behavior in kind**, not a mistake.

---

## 🛠️ How I Troubleshot the Issue

Steps I followed to debug:

```bash
kubectl get pods
kubectl get svc
kubectl get endpoints portfolio-svc
kubectl describe svc portfolio-svc

✅ Solution Used (Recommended for Local Setup)

I accessed the application using port forwarding:

kubectl port-forward svc/portfolio-svc 8080:80

http://localhost:8080

🎉 The website worked perfectly.



