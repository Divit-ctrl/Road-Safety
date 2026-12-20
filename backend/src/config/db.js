import mongoose from 'mongoose';
export async function connectDB(){
 const uri=process.env.MONGODB_URI;
 if(!uri) throw new Error('MONGODB_URI is required. Copy .env.example to .env and configure MongoDB.');
 await mongoose.connect(uri,{serverSelectionTimeoutMS:5000});
 console.log('MongoDB connected');
}
